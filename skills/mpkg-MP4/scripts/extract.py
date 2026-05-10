"""Extract MP4 from PKGM container files (.mpkg)."""
import os, sys, struct

def extract_mp4(src_path, dst_path=None):
    if not os.path.exists(src_path):
        print(f"Error: {src_path} not found")
        return False

    with open(src_path, 'rb') as f:
        data = f.read()

    ftyp_pos = data.find(b'ftyp')
    if ftyp_pos < 0:
        print(f"Error: no MP4 data found in {src_path}")
        return False

    mp4_start = ftyp_pos - 4
    mp4_data = data[mp4_start:]

    # Trim trailing data after last moov box
    moov_pos = mp4_data.rfind(b'moov')
    if moov_pos >= 0:
        moov_size = struct.unpack_from('>I', mp4_data, moov_pos - 4)[0]
        mp4_end = moov_pos - 4 + moov_size
        mp4_data = mp4_data[:mp4_end]

    if dst_path is None:
        base = os.path.splitext(src_path)[0]
        dst_path = base + '.mp4'

    with open(dst_path, 'wb') as f:
        f.write(mp4_data)

    size_mb = len(mp4_data) / 1024 / 1024
    print(f"Saved: {dst_path} ({size_mb:.1f} MB)")
    return True


def find_mpkg_files(directory=None):
    """Find all .mpkg files on the desktop."""
    if directory is None:
        directory = os.path.join(os.environ['USERPROFILE'], 'Desktop')

    files = []
    for f in os.listdir(directory):
        if f.lower().endswith('.mpkg'):
            files.append(os.path.join(directory, f))
    return sorted(files)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            if os.path.isdir(arg):
                for f in find_mpkg_files(arg):
                    extract_mp4(f)
            else:
                extract_mp4(arg)
    else:
        files = find_mpkg_files()
        if not files:
            print("No .mpkg files found on desktop")
        else:
            for f in files:
                extract_mp4(f)
