# Zoom lens, 6 elements, 5.98 to 17.3 mm, f/2.87 to 5.14

- lens: US7319563B2/example-2
- source: US7319563B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 17.3
- f_number: 2.87 to 5.14
- half_field_deg: 31.55 to 11.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device and camera". It has 6 elements and 5 aspheric surfaces. The focal length is 5.98 to 17.3 mm
at f/2.87 to 5.14, with a half field of 31.55 to 11.61 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.98 | 2.87 | 31.545 | 16.901 | 3.859 | 3.559 | 0.610344 |
| 2 | 9.74 | 3.56 | 20.27 | 7.331 | 7.678 | 3.358 | 0.556609 |
| 3 | 17.3 | 5.14 | 11.605 | 1.619 | 15.865 | 1.502 | 0.589897 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.896 | 1.5 | 1.80431 / 40.9 | element 1 |
| 2 | 6 | 1.433 | air | asphere |
| 3 | 9.566 | 2 | 1.80518 / 25.5 | element 2 |
| 4 | 39.207 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 4.953 | 2.35 | 1.80431 / 40.9 | element 3, asphere |
| 7 | -4.806 | 0.5 | 1.71736 / 29.5 | element 4 |
| 8 | 4.633 | 1 | 1.66547 / 55.2 | element 5 |
| 9 | 5.037 | d9 | air | asphere |
| 10 | 21.222 | 1.3 | 1.60602 / 57.4 | element 6, asphere |
| 11 | -22.956 | d11 | air | asphere |
| 12 | infinity | 2.04 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.102419 | -3.6605E-04 | 5.76483E-07 | -2.78154E-07 | -8.64232E-09 | 5.03171E-10 | -9.58343E-12 | -3.38616E-14 |
| 6 | -0.923698 | 7.55352E-04 | 2.63999E-05 | -3.2799E-06 | 0 | 0 | 0 | 0 |
| 9 | 0 | 3.34594E-03 | 2.52795E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | -2.05546E-04 | 2.02553E-04 | -4.01632E-05 | 2.85595E-06 | -7.82626E-08 | 0 | 0 |
| 11 | 0 | 2.51552E-04 | 8.76993E-05 | -1.98769E-05 | 1.12546E-06 | -4.69895E-08 | 3.35774E-09 | -1.29542E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.74 | mm | 0.039 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
