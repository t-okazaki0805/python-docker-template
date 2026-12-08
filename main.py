import os
import argparse

import numpy as np


def parse_args():
    parser = argparse.ArgumentParser(description='度数をラジアンに変換します')
    parser.add_argument('degrees', type=float, help='変換する度数')
    return parser.parse_args()


def save_result(output_dir, degrees, radians):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "result.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"{degrees} degrees = {radians} radians\n")


def main():
    args = parse_args()
    radians = np.radians(args.degrees)
    print(radians)

    output_dir = os.environ.get("OUTPUT_DIR", "./output")
    save_result(output_dir, args.degrees, radians)


if __name__ == "__main__":
    main()
