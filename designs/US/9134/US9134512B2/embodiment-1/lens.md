# Zoom lens, 19 elements, 18.75 to 270.67 mm, f/3.18 to 5.88

- lens: US9134512B2/embodiment-1
- source: US9134512B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.75 to 270.67
- f_number: 3.18 to 5.88
- half_field_deg: 36.08 to 2.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 4 aspheric surfaces. The focal length is 18.75 to 270.67 mm at
f/3.18 to 5.88, with a half field of 36.08 to 2.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.75 | 3.18 | 36.08 | 0.41 | 32.24 | 1.82 | 9.16 | 0.94 | 35.76 |
| 2 | 59.52 | 4.69 | 12.93 | 27.22 | 15.49 | 7.39 | 3.59 | 0.96 | 56.72 |
| 3 | 270.67 | 5.88 | 2.89 | 58.52 | 0.47 | 10.06 | 0.92 | 0.91 | 71.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.267 | 1.1 | 1.7495 / 35.3 | element 1 |
| 2 | 56.531 | 9.15 | 1.497 / 81.5 | element 2 |
| 3 | -462.423 | 0.12 | air |  |
| 4 | 56.973 | 5.1 | 1.497 / 81.5 | element 3 |
| 5 | 339.321 | d5 | air |  |
| 6 | 45.434 | 1.2 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 15.218 | 7.47 | air |  |
| 8 | -37.803 | 1.09 | 1.816 / 46.6 | element 5 |
| 9 | 36.183 | 0.15 | air |  |
| 10 | 27.918 | 4.6 | 1.84666 / 23.9 | element 6 |
| 11 | -47.92 | 1.57 | air |  |
| 12 | -23.87 | 0.87 | 1.7725 / 49.6 | element 7 |
| 13 | -245.672 | d13 | air |  |
| 14 | infinity | 0.66 | air | stop |
| 15 | 21.615 | 2.76 | 1.64769 / 33.8 | element 8 |
| 16 | 141.673 | 1.23 | air | asphere |
| 17 | 55.773 | 2.71 | 1.58144 / 40.8 | element 9 |
| 18 | -333.154 | 0.09 | air |  |
| 19 | 42.193 | 0.9 | 1.80518 / 25.4 | element 10 |
| 20 | 12.349 | 5.01 | 1.51633 / 64.1 | element 11 |
| 21 | -275.204 | d21 | air |  |
| 22 | -29.049 | 2.07 | 1.85026 / 32.3 | element 12, asphere |
| 23 | -15.359 | 0.76 | 1.6968 / 55.5 | element 13 |
| 24 | 81.782 | d24 | air |  |
| 25 | 83 | 3.49 | 1.48749 / 70.2 | element 14, asphere |
| 26 | -26.399 | 0 | air |  |
| 27 | 117.198 | 4.05 | 1.497 / 81.5 | element 15 |
| 28 | -23.283 | 1.05 | 1.84666 / 23.9 | element 16 |
| 29 | -152.463 | 0.14 | air |  |
| 30 | 58.079 | 3.55 | 1.801 / 35 | element 17 |
| 31 | -50.647 | d31 | air |  |
| 32 | -372.933 | 2.79 | 1.84666 / 23.9 | element 18 |
| 33 | -34.747 | 1.07 | 1.816 / 46.6 | element 19 |
| 34 | 33.628 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.41662E-06 | 4.06417E-09 | -5.44223E-11 | 1.86232E-13 |
| 16 | 0 | 1.07693E-05 | 1.03287E-08 | -1.30214E-11 | 0 |
| 22 | 0 | 3.01237E-06 | 3.34207E-09 | -2.22213E-10 | 2.46915E-12 |
| 25 | 0 | -1.82792E-05 | 2.52931E-08 | -5.32668E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.75 | mm | 0.075 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 59.52 | mm | 0.238 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 270.67 | mm | 1.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
