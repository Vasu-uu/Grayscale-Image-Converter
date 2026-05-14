import argparse
import cv2


def convert_to_grayscale(img_bgr):
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)


def main():
    parser = argparse.ArgumentParser(description="Convert a color image to grayscale.")
    parser.add_argument("input", help="Path to the input image")
    parser.add_argument(
        "-o",
        "--output",
        default="grayscale_result.jpg",
        help="Output file path (default: grayscale_result.jpg)",
    )
    args = parser.parse_args()

    img = cv2.imread(args.input)
    if img is None:
        print(f"Error: Could not read '{args.input}'.")
        return 1

    gray_img = convert_to_grayscale(img)
    if not cv2.imwrite(args.output, gray_img):
        print(f"Error: Could not write '{args.output}'.")
        return 1

    print(f"Saved grayscale image to '{args.output}'.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
