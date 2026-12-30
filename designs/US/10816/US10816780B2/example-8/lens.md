# Fisheye projection lens with an image inside, 25 elements, 1.3989 mm, f/2.9014

- lens: US10816780B2/example-8
- source: US10816780B2
- example: Example 8, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3989
- f_number: 2.9014
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 25 elements with spherical
surfaces only. The focal length is 1.3989 mm at f/2.9014, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 42.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.9324 | 1 | 2.0509 / 26.9 |  |
| 2 | 4.4576 | 1.5035 | air |  |
| 3 | 5.0519 | 0.5 | 2.0509 / 26.9 |  |
| 4 | 2.0907 | 0.9303 | air |  |
| 5 | 37.6989 | 1.2612 | 1.7704 / 48.3 |  |
| 6 | -1.7486 | 0.5 | 1.759 / 29.4 |  |
| 7 | 35.3518 | 0.341 | air |  |
| 8 | -30.0907 | 2.5472 | 1.497 / 81.6 |  |
| 9 | -3.495 | 0.15 | air |  |
| 10 | -40.424 | 2.3237 | 1.497 / 81.6 |  |
| 11 | -6.3563 | 0.15 | air |  |
| 12 | -39.2536 | 2.1303 | 1.67393 / 57.2 |  |
| 13 | -7.8147 | 0.8206 | air |  |
| 14 | -6.0564 | 0.5 | 1.8362 / 26.9 |  |
| 15 | -8.3851 | 0.1499 | air |  |
| 16 | 24.1986 | 1.5782 | 1.71554 / 55.1 |  |
| 17 | -77.9892 | 0.1498 | air |  |
| 18 | 8.3592 | 2.7484 | 1.84637 / 23.8 |  |
| 19 | -51.7298 | 0.7458 | air |  |
| 20 | -14.3469 | 7 | 1.83654 / 24.0 |  |
| 21 | -58.6946 | 1.8673 | air |  |
| 22 | -4.7134 | 0.7167 | 1.51986 / 67.0 |  |
| 23 | -7.1756 | 0.15 | air |  |
| 24 | -7.8307 | 0.8426 | 1.59253 / 61.8 |  |
| 25 | 12.3746 | 3.5876 | air |  |
| 26 | -15.1189 | 2.0324 | 1.81727 / 28.8 |  |
| 27 | -7.8148 | 0.4441 | air |  |
| 28 | 25.9487 | 3 | 1.80384 / 36.4 |  |
| 29 | -13.9007 | 0.6763 | air |  |
| 30 | 9.5056 | 1.5989 | 1.78487 / 48.2 |  |
| 31 | 20.1911 | 1.6362 | air |  |
| 32 | -8.4659 | 0.8727 | 1.80875 / 29.6 |  |
| 33 | 4.116 | 1.8936 | 1.49685 / 64.5 |  |
| 34 | 28.2847 | 1.0005 | air |  |
| 35 | 11.2595 | 1.5262 | 1.83469 / 24.1 |  |
| 36 | -8.2988 | 0.1517 | air |  |
| 37 | 40.9267 | 0.5017 | 1.60869 / 36.7 |  |
| 38 | 4.5469 | 0.3546 | air |  |
| 39 | 6.3457 | 1.4921 | 1.7225 / 54.9 |  |
| 40 | -3.6567 | 0.5002 | 1.73175 / 27.7 |  |
| 41 | 4.8153 | 0.3989 | air |  |
| 42 | infinity | 0.1507 | air | stop |
| 43 | 4.0519 | 2.3584 | 1.84113 / 23.9 |  |
| 44 | 2.551 | 1.8697 | 1.497 / 81.6 |  |
| 45 | -11.584 | 1.2761 | air |  |
| 46 | 4.7605 | 2.0581 | 1.72932 / 54.5 |  |
| 47 | 5.1065 | 1 | air |  |
| 48 | infinity | 0.8 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | 1.18223 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3989 | mm | 0.0056 | printed | Table 22 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The printed height of the picture on the display is 2.4385 mm.
- The printed distance behind the last surface (BF) is 0.00613. The sum of all spaces is then 1.1761
  short of the printed total length of 62.9694, and the image lies just that much further back. The
  last distance here is 1.18223.
- The table was read by an AI from the text of the patent and traced before it was taken.
