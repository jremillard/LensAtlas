# Zoom lens, 11 elements, 4.55 to 104.67 mm, f/3.05 to 7

- lens: US8564711B2/example-3
- source: US8564711B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.55 to 104.67
- f_number: 3.05 to 7
- half_field_deg: 44.52 to 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.55 to 104.67 mm at
f/3.05 to 7, with a half field of 44.52 to 2.08 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.05 | 44.515 | 0.31 | 17.18 | 3.54 | 2.37 | 5.25 |
| 2 | 9.26 | 3.99 | 22.365 | 5.05 | 10.03 | 6.34 | 5.51 | 4.36 |
| 3 | 21.1 | 5.12 | 10.025 | 13.23 | 5.43 | 10.48 | 7.02 | 3.06 |
| 4 | 50.06 | 6.36 | 4.31 | 21.73 | 3.32 | 11.61 | 10.55 | 0.74 |
| 5 | 104.67 | 7 | 2.075 | 26.7 | 0.9 | 9.68 | 15.16 | 1.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.622 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 25.376 | 0.1 | air |  |
| 3 | 26.504 | 3.35 | 1.497 / 81.54 | element 2 |
| 4 | -202.144 | 0.15 | air |  |
| 5 | 20.762 | 2.72 | 1.497 / 81.54 | element 3 |
| 6 | 103.805 | d6 | air |  |
| 7 | 67.214 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 5.625 | 3.05 | air |  |
| 9 | -9.891 | 0.45 | 1.7425 / 49.27 | element 5, asphere |
| 10 | 31.018 | 0.36 | air | asphere |
| 11 | 20.003 | 1.45 | 1.94595 / 17.98 | element 6 |
| 12 | -48.069 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 7.119 | 2.7 | 1.58313 / 59.46 | element 7, asphere |
| 15 | -57.504 | 0.94 | air | asphere |
| 16 | 22.237 | 0.84 | 1.90366 / 31.32 | element 8 |
| 17 | 5.353 | 2.4 | 1.51633 / 64.14 | element 9 |
| 18 | -10.877 | d18 | air |  |
| 19 | -31.402 | 0.4 | 1.51633 / 64.14 | element 10 |
| 20 | 9.037 | d20 | air |  |
| 21 | 19.309 | 2.5 | 1.4971 / 81.56 | element 11, asphere |
| 22 | -12.531 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.29E-05 | 1.45E-05 | -2.67E-06 | 7.32E-08 |
| 10 | 0 | -7.6E-05 | 1.28E-05 | -2.05E-06 | 6.34E-08 |
| 14 | 0 | -2.65E-04 | 1.33E-05 | -1.55E-06 | 4.8E-08 |
| 15 | 0 | 3.01E-04 | 1.59E-05 | -2.08E-06 | 7.3E-08 |
| 21 | 0 | 3.59E-05 | -3.3E-05 | 1.47E-06 | -2.92E-08 |
| 22 | 0 | 2.99E-04 | -4.04E-05 | 1.63E-06 | -2.87E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.515 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.26 | mm | 0.037 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.1 | mm | 0.0844 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 50.06 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 104.67 | mm | 0.419 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
