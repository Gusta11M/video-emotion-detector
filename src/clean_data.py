import os
import shutil

# ================= CONFIGURATION =================
# Path to raw dataset folder (Relative to this script in 'src')
DATASET_ROOT = os.path.join(os.path.dirname(__file__), '../data/raw_dataset')
# Path where cleaned dataset will be placed
CLEAN_DATASET_ROOT = os.path.join(os.path.dirname(__file__), '../data/clean_dataset')

# Set to False to actually copy files (True will only simulate actions)
DRY_RUN = False

# Whitelist: Files containing these strings will be KEPT (copied to clean folder).
PATTERNS_TO_KEEP = [
    "audio_mfcc_window20ms",  # Audio Features
    "face_vgg16_features",    # Video Features
    ".csv", ".txt", ".json"   # Labels/Metadata
]
# =================================================

def clean_data():
    copied_count = 0
    skipped_count = 0

    print(f"--- Scanning Directory: {os.path.abspath(DATASET_ROOT)} ---\n")

    if not os.path.exists(DATASET_ROOT):
        print(f"❌ Error: Data folder not found at {DATASET_ROOT}")
        return

    print(f"Target clean dataset folder: {os.path.abspath(CLEAN_DATASET_ROOT)}\n")

    # Walk through all subdirectories and copy kept files preserving structure
    for dirpath, dirnames, filenames in os.walk(DATASET_ROOT):
        for filename in filenames:
            full_path = os.path.join(dirpath, filename)
            rel_path = os.path.relpath(full_path, DATASET_ROOT)

            # Check if file matches any pattern in our Keep List
            is_necessary = any(pattern in filename for pattern in PATTERNS_TO_KEEP)

            if is_necessary:
                target_path = os.path.join(CLEAN_DATASET_ROOT, rel_path)
                target_dir = os.path.dirname(target_path)

                if DRY_RUN:
                    print(f"[WOULD COPY] {rel_path} -> {os.path.relpath(target_path)}")
                else:
                    try:
                        os.makedirs(target_dir, exist_ok=True)
                        shutil.copy2(full_path, target_path)
                        # print(f"[COPIED] {rel_path} -> {os.path.relpath(target_path)}")
                    except Exception as e:
                        print(f"[ERROR] Could not copy {rel_path}: {e}")
                copied_count += 1
            else:
                if DRY_RUN:
                    print(f"[SKIP] {rel_path}")
                skipped_count += 1

    print("\n" + "="*30)
    print(f"SUMMARY ({'DRY RUN' if DRY_RUN else 'ACTUAL COPY'})")
    print(f"Files copied (kept):   {copied_count}")
    print(f"Files skipped:         {skipped_count}")
    print("="*30)


if __name__ == "__main__":
    clean_data()