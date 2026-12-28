# Zoom lens, 7 elements, 5.07 to 19.44 mm, f/3.01 to 6.74

- lens: US8879162B2/example-15
- source: US8879162B2
- example: Example 15, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 19.44
- f_number: 3.01 to 6.74
- half_field_deg: 41.79 to 10.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 8 aspheric surfaces. The focal length is 5.07 to 19.44 mm at
f/3.01 to 6.74, with a half field of 41.79 to 10.71 degrees. The table gives 3 positions.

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
| 1 | 5.07 | 3.01 | 41.79 | 11.54 | 2.4 | 2.98 |
| 2 | 9.67 | 4.3 | 21.19 | 5 | 8.02 | 2.22 |
| 3 | 19.44 | 6.74 | 10.705 | 0.71 | 17.58 | 2.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.103 | 0.7 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 6.08 | 1.63 | air | asphere |
| 3 | 12.224 | 1.6 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14.339 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.637 | 1.32 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -14.558 | 0.1 | air | asphere |
| 8 | 6.868 | 1.54 | 1.58313 / 59.38 | element 4 |
| 9 | -30.457 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.127 | d10 | air |  |
| 11 | -20 | 1.7 | 1.5311 / 55.91 | element 6 |
| 12 | -5.921 | d12 | air | asphere |
| 13 | -20 | 0.6 | 1.5311 / 55.91 | element 7, asphere |
| 14 | -20 | 0.35 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.8526E-04 | -2.20115E-05 | 2.09565E-07 | 0 |
| 2 | -0.725 | 1.44973E-03 | 3.65628E-05 | -7.16116E-07 | 0 |
| 3 | 0 | -2.87425E-04 | 0 | 0 | 0 |
| 4 | 0 | -8.85291E-04 | -1.59274E-05 | 1.8484E-07 | 7.29044E-10 |
| 6 | -0.488 | -6.21463E-04 | -7.36334E-06 | -6.97893E-06 | 0 |
| 7 | 0 | 5.11002E-04 | -2.01008E-05 | -6.5461E-06 | 0 |
| 12 | 0 | 1.33262E-03 | -2.36264E-05 | 5.79195E-07 | 1.09061E-08 |
| 13 | 0 | 2.40459E-04 | -5.80855E-05 | 1.61734E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 9.67 | mm | 0.0387 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 19.44 | mm | 0.0778 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
