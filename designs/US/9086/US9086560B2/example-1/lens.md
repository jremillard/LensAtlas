# Zoom lens, 15 elements, 15.7 to 23.56 mm, f/2.11 to 2.34

- lens: US9086560B2/example-1
- source: US9086560B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.7 to 23.56
- f_number: 2.11 to 2.34
- half_field_deg: 39.7 to 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image projection apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 15.7 to 23.56
mm at f/2.11 to 2.34, with a half field of 39.7 to 29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d16 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.7 | 2.11 | 39.7 | 41.72 | 2 | 26.79 | 1.2 | 5.21 | 1 | 7.089559 |
| 2 | 19.31 | 2.23 | 34 | 22.44 | 7.34 | 27.56 | 4.28 | 4.78 | 11.52 | 6.999729 |
| 3 | 23.56 | 2.34 | 29 | 5.22 | 11.47 | 26.81 | 9.17 | 2.87 | 22.38 | 6.887121 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.488 | 3 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 31.357 | 16.34 | air |  |
| 3 | 68.116 | 3.28 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 29.195 | 14.77 | air |  |
| 5 | -30.98 | 1.8 | 1.59522 / 67.7 | element 3 |
| 6 | 146.872 | 4.88 | air |  |
| 7 | 190.933 | 2 | 1.92286 / 18.9 | element 4 |
| 8 | 75.488 | 8.97 | 1.72047 / 34.7 | element 5 |
| 9 | -44.004 | d9 | air |  |
| 10 | 66.457 | 3.83 | 1.48749 / 70.2 | element 6 |
| 11 | 520.687 | d11 | air |  |
| 12 | 110.783 | 3.27 | 1.80809 / 22.8 | element 7 |
| 13 | -559.048 | d13 | air |  |
| 14 | 335.957 | 5.16 | 1.51633 / 64.1 | element 8 |
| 15 | -26.312 | 3.5 | 1.883 / 40.8 | element 9 |
| 16 | -39.169 | d16 | air |  |
| 17 | infinity | 0.75 | air | stop |
| 18 | -66.375 | 1.3 | 1.85026 / 32.3 | element 10 |
| 19 | 26.831 | 5.44 | 1.51633 / 64.1 | element 11 |
| 20 | -47.104 | d20 | air |  |
| 21 | -23.871 | 1.5 | 1.85026 / 32.3 | element 12 |
| 22 | 93.367 | 6.45 | 1.51633 / 64.1 | element 13 |
| 23 | -29.986 | 0.5 | air |  |
| 24 | 156.797 | 10.05 | 1.43875 / 94.9 | element 14 |
| 25 | -30.236 | d25 | air |  |
| 26 | 77.314 | 5.3 | 1.80809 / 22.8 | element 15 |
| 27 | -302.74 | 2.75 | air |  |
| 28 | infinity | 37.84 | 1.51633 / 64.1 |  |
| 29 | infinity | 19.5 | 1.80518 / 25.4 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.17103E-06 | -5.6043E-09 | 6.08849E-12 | -3.74125E-15 | 1.32338E-18 |
| 3 | 0 | -4.10143E-06 | 1.70376E-09 | 3.97816E-13 | -1.03186E-14 | 1.07533E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.7 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 13.1 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 19.31 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.0 deg, position 2 | 13.1 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.56 | mm | 0.0942 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.0 deg, position 3 | 13.1 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
