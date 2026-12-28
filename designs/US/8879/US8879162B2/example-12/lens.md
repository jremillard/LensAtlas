# Zoom lens, 7 elements, 4.69 to 18.02 mm, f/2.93 to 6.58

- lens: US8879162B2/example-12
- source: US8879162B2
- example: Example 12, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 18.02
- f_number: 2.93 to 6.58
- half_field_deg: 43.56 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.69 to 18.02 mm at
f/2.93 to 6.58, with a half field of 43.56 to 11.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.93 | 43.565 | 11.31 | 2.39 | 2.82 |
| 2 | 8.89 | 4.16 | 22.965 | 4.91 | 7.85 | 2.19 |
| 3 | 18.02 | 6.58 | 11.55 | 0.7 | 17.62 | 2.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.203 | 0.97 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 5.089 | 1.45 | air | asphere |
| 3 | 7.582 | 1.45 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14.339 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.273 | 1.34 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -13.794 | 0.1 | air | asphere |
| 8 | 6.82 | 1.3 | 1.58313 / 59.38 | element 4 |
| 9 | -12.852 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 2.984 | d10 | air |  |
| 11 | -111.414 | 1.7 | 1.5311 / 55.91 | element 6 |
| 12 | -7.573 | d12 | air | asphere |
| 13 | -20 | 0.6 | 1.5311 / 55.91 | element 7, asphere |
| 14 | -20 | 0.35 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.38948E-04 | -1.89877E-05 | 1.53083E-07 | 0 |
| 2 | -0.544 | 3.37209E-04 | 5.93235E-05 | -1.54405E-06 | 0 |
| 3 | 0 | -9.22596E-04 | 0 | 0 | 0 |
| 4 | 0 | -8.85291E-04 | -1.59274E-05 | 1.8484E-07 | 7.29044E-10 |
| 6 | -0.481 | -6.76398E-04 | 1.00401E-05 | -1.75193E-06 | 0 |
| 7 | 0 | 7.39068E-04 | -1.23302E-05 | 8.91419E-08 | 0 |
| 12 | 0 | 9.89209E-04 | -3.82046E-05 | 1.19895E-06 | -9.86232E-09 |
| 13 | 0 | 3.00631E-04 | -7.68117E-05 | 2.34649E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 8.89 | mm | 0.0356 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 18.02 | mm | 0.0721 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
