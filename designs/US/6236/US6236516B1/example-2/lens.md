# Zoom lens, 15 elements, 28.9 to 101.58 mm, f/3.57 to 4.67

- lens: US6236516B1/example-2
- source: US6236516B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.58
- f_number: 3.57 to 4.67
- half_field_deg: 36.81 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 15 elements with spherical surfaces only. The focal length is 28.9 to 101.58 mm at
f/3.57 to 4.67, with a half field of 36.81 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d13 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.57 | 36.81 | 0.5 | 6.87 | 14.94 | 2.58 | 7.7 | 42.285946 |
| 2 | 50 | not given | not given | 11.27 | 7.74 | 8.77 | 6.69 | 3.59 | 49.4787 |
| 3 | 101.58 | 4.67 | 12.05 | 24.99 | 10.17 | 2.29 | 10.13 | 0.15 | 56.880185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.026 | 2 | 1.846659 / 23.8 | element 1 |
| 2 | 51.893 | 6.04 | 1.696797 / 55.5 | element 2 |
| 3 | 424.3 | 0.12 | air |  |
| 4 | 44.599 | 4.78 | 1.696797 / 55.5 | element 3 |
| 5 | 129.757 | d5 | air |  |
| 6 | 66.293 | 1.2 | 1.712995 / 53.8 | element 4 |
| 7 | 15.769 | d7 | air |  |
| 8 | -66.529 | 1.1 | 1.882997 / 40.8 | element 5 |
| 9 | 24.176 | 1.13 | air |  |
| 10 | 24.357 | 3.26 | 1.846658 / 23.9 | element 6 |
| 11 | -53.985 | 0.35 | air |  |
| 12 | -38.85 | 1.1 | 1.834 / 37.2 | element 7 |
| 13 | 112.86 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 24.496 | 1.2 | 1.846659 / 23.8 | element 8 |
| 16 | 13.997 | 5.42 | 1.603112 / 60.7 | element 9 |
| 17 | -66.163 | 0.12 | air |  |
| 18 | 28.916 | 1.86 | 1.772499 / 49.6 | element 10 |
| 19 | 61.152 | d19 | air |  |
| 20 | -39.67 | 2.92 | 1.755199 / 27.5 | element 11 |
| 21 | -12.463 | 1.1 | 1.804 / 46.6 | element 12 |
| 22 | -564.896 | d22 | air |  |
| 23 | 206.93 | 5.62 | 1.48749 / 70.2 | element 13 |
| 24 | -18.031 | 0.12 | air |  |
| 25 | 86.97 | 2.65 | 1.696797 / 55.5 | element 14 |
| 26 | -67.777 | 2.81 | air |  |
| 27 | -18.1 | 1.4 | 1.846659 / 23.8 | element 15 |
| 28 | -49.826 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.58 | mm | 0.406 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
