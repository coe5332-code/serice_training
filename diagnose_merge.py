"""
Diagnose why BSK merge is failing
Run: python diagnose_merge_issue.py
"""
import os
import sys
import pandas as pd
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
os.environ['DATA_SOURCE'] = 'csv'

print("="*70)
print("DIAGNOSING BSK MERGE ISSUE")
print("="*70)

# Load data
from ai_service.data_provider import get_all_data
services_df, bsk_df, deos_df, provisions_df = get_all_data()

print("\n" + "="*70)
print("ISSUE #1: Does 'bsk_name' column exist in bsk_master.csv?")
print("="*70)
print(f"\nColumns in bsk_df: {list(bsk_df.columns)}\n")

has_bsk_name = 'bsk_name' in bsk_df.columns
print(f"Has 'bsk_name' column? {has_bsk_name}")

if not has_bsk_name:
    print("\n❌ PROBLEM FOUND: 'bsk_name' column does NOT exist!")
    print("\nPossible name columns:")
    name_cols = [col for col in bsk_df.columns if 'name' in col.lower() or 'center' in col.lower()]
    for col in name_cols:
        print(f"  - {col}")
    print("\n💡 SOLUTION: Rename the correct column to 'bsk_name'")
else:
    print("✅ 'bsk_name' column exists")
    
    # Check if it has values
    null_count = bsk_df['bsk_name'].isna().sum()
    print(f"   Null values: {null_count}/{len(bsk_df)}")
    
    if null_count > 0:
        print("\n⚠️  Some BSKs have null names in the CSV file itself!")
    
    # Show sample
    print("\nSample bsk_name values:")
    print(bsk_df[['bsk_id', 'bsk_name']].head(5))

print("\n" + "="*70)
print("ISSUE #2: Do bsk_id values match between tables?")
print("="*70)

# Get unique IDs
bsk_ids_in_master = set(bsk_df['bsk_id'].unique())
bsk_ids_in_provisions = set(provisions_df['bsk_id'].unique())

print(f"\nUnique bsk_id in bsk_master.csv:  {len(bsk_ids_in_master)}")
print(f"Unique bsk_id in provision.csv:    {len(bsk_ids_in_provisions)}")

# Check data types
print(f"\nbsk_id type in bsk_master:  {bsk_df['bsk_id'].dtype}")
print(f"bsk_id type in provision:   {provisions_df['bsk_id'].dtype}")

# Check for matches
common_ids = bsk_ids_in_master & bsk_ids_in_provisions
print(f"\nCommon bsk_id values: {len(common_ids)}")

if len(common_ids) == 0:
    print("\n❌ PROBLEM FOUND: NO common bsk_id values!")
    print("\nSample bsk_id from bsk_master.csv:")
    print(f"  {list(bsk_df['bsk_id'].head(5))}")
    print("\nSample bsk_id from provision.csv:")
    print(f"  {list(provisions_df['bsk_id'].head(5))}")
    print("\n💡 SOLUTION: bsk_id format is different between files!")
    print("   They might be: '1' vs 1, or 'BSK001' vs 1, etc.")
elif len(common_ids) < len(bsk_ids_in_provisions):
    print(f"\n⚠️  Only {len(common_ids)} out of {len(bsk_ids_in_provisions)} BSKs match!")
    
    # Find missing IDs
    missing_ids = bsk_ids_in_provisions - bsk_ids_in_master
    print(f"\nBSKs in provisions but NOT in bsk_master: {len(missing_ids)}")
    print(f"Sample missing IDs: {list(missing_ids)[:5]}")
else:
    print("✅ All BSKs in provisions exist in bsk_master")

print("\n" + "="*70)
print("ISSUE #3: Does the merge work?")
print("="*70)

# Simulate what the recommendation code does
print("\nSimulating recommendation merge...")

# Get some BSKs from provisions
sample_bsk_ids = provisions_df['bsk_id'].value_counts().head(3).reset_index()
sample_bsk_ids.columns = ['bsk_id', 'usage_count']

print(f"\nSample BSKs to merge:")
print(sample_bsk_ids)

# Try the merge
merged = sample_bsk_ids.merge(bsk_df, on='bsk_id', how='left')

print(f"\nAfter merge:")
if 'bsk_name' in merged.columns:
    print(merged[['bsk_id', 'usage_count', 'bsk_name']])
    
    null_count = merged['bsk_name'].isna().sum()
    if null_count > 0:
        print(f"\n❌ PROBLEM FOUND: {null_count} names are NaN after merge!")
        print("\nBSKs with NaN names:")
        print(merged[merged['bsk_name'].isna()][['bsk_id', 'usage_count']])
    else:
        print("\n✅ Merge successful! All names present.")
else:
    print("\n❌ PROBLEM: 'bsk_name' column doesn't exist after merge!")
    print(f"Columns after merge: {list(merged.columns)}")

print("\n" + "="*70)
print("SUMMARY & SOLUTION")
print("="*70)

# Determine the issue
if not has_bsk_name:
    print("\n🎯 ROOT CAUSE: Column name mismatch")
    print("\nYour bsk_master.csv doesn't have a 'bsk_name' column.")
    print("It probably has a different name like 'bsk_center' or 'center_name'")
    print("\n📝 SOLUTION:")
    print("   1. Look at the column list above")
    print("   2. Find which column contains BSK names")
    print("   3. Run this command to rename it:")
    print("\n   python -c \"")
    print("   import pandas as pd")
    print("   df = pd.read_csv('data/bsk_master.csv')")
    print("   df = df.rename(columns={'YOUR_COLUMN_NAME': 'bsk_name'})")
    print("   df.to_csv('data/bsk_master.csv', index=False)")
    print("   print('Fixed!')\"")

elif len(common_ids) == 0:
    print("\n🎯 ROOT CAUSE: bsk_id mismatch")
    print("\nThe bsk_id values don't match between your CSV files")
    print("\n📝 SOLUTION:")
    print("   Check if bsk_id format is consistent:")
    print("   - provision.csv might have: 1, 2, 3")
    print("   - bsk_master.csv might have: '1', '2', '3' (strings)")
    print("   Or different ID systems entirely")

else:
    print("\n🎯 ROOT CAUSE: Partial data issue")
    print("\nSome BSKs in provisions don't exist in bsk_master")
    print("\n📝 SOLUTION:")
    print("   Either add missing BSKs to bsk_master.csv")
    print("   Or filter out provisions with unknown BSKs")

print("\n" + "="*70)