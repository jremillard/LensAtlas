# Zoom lens, 7 elements, 5.08 to 19.71 mm, f/2.69 to 6.22

- lens: US8081253B2/example-2
- source: US8081253B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 19.71
- f_number: 2.69 to 6.22
- half_field_deg: 39.15 to 10.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 6 aspheric surfaces. The focal length is 5.08 to 19.71 mm at
f/2.69 to 6.22, with a half field of 39.15 to 10.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.08 | 2.69 | 39.145 | 12.17 | 2.6 | 3.43 |
| 2 | 8.03 | 3.49 | 25.825 | 7.34 | 6.63 | 2.64 |
| 3 | 19.71 | 6.22 | 10.845 | 1.3 | 18.43 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.624 | 0.8 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 7.102 | 1.51 | air | asphere |
| 3 | 8.465 | 1.25 | 1.92286 / 18.9 | element 2 |
| 4 | 15 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 4.584 | 1.68 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -15.102 | 0.1 | air | asphere |
| 8 | 6.386 | 1.2 | 1.8061 / 40.92 | element 4 |
| 9 | 22.01 | 0.5 | 1.80518 / 25.42 | element 5 |
| 10 | 3.04 | d10 | air |  |
| 11 | -13 | 0.8 | 1.52542 / 55.78 | element 6, asphere |
| 12 | -12.693 | 0.1 | air |  |
| 13 | -23.585 | 2.02 | 1.52542 / 55.78 | element 7 |
| 14 | -6.191 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.6521E-04 | -1.84232E-05 | 1.54796E-07 | 0 |
| 2 | 0.775 | 6.83359E-04 | -1.28637E-05 | 2.06468E-07 | -3.45662E-08 |
| 6 | -1.904 | 1.02323E-03 | 5.25597E-07 | -4.66818E-06 | -7.03594E-08 |
| 7 | 0 | 2.16799E-04 | 2.80625E-05 | -7.06696E-06 | 0 |
| 11 | 0 | -1.21144E-03 | 4.31564E-05 | 0 | 0 |
| 14 | -1.253 | -7.50374E-04 | 2.86564E-05 | -3.30381E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.145 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.03 | mm | 0.0321 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.71 | mm | 0.0788 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.85297): real trace with the printed half angles gives
  image height 3.85 at all positions, against the printed IH 3.6.
