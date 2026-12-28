# Zoom lens, 9 elements, 2.94 to 11.4 mm, f/1.27 to 3.14

- lens: US9753263B2/embodiment-5
- source: US9753263B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.94 to 11.4
- f_number: 1.27 to 3.14
- half_field_deg: 38.72 to 8.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 5
aspheric surfaces. The focal length is 2.94 to 11.4 mm at f/1.27 to 3.14, with a half field of 38.72
to 8.54 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 2.94 | 1.27 | 38.715 | 13.97 | 10.9 | 1.65 |
| 2 | 11.4 | 3.14 | 8.535 | 3.41 | 0.4 | 12.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.426 | 0.85 | 1.9537 / 32.3188 | element 1 |
| 2 | 7.04 | 5.65 | air |  |
| 3 | -16 | 0.6 | 1.4875 / 70.4412 | element 2 |
| 4 | 14.592 | 2.21 | 2.0017 / 19.324 | element 3 |
| 5 | 71.4 | d5 | air | asphere |
| 6 | infinity | 0.21 | 1.518 / 74.6 |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | d8 | air |  |
| 9 | 8.03 | 3.36 | 1.5533 / 71.6846 | element 4, asphere |
| 10 | -90.12 | 0.15 | air | asphere |
| 11 | 10.539 | 3.67 | 1.437 / 95.1004 | element 5 |
| 12 | -22.715 | 0.15 | air |  |
| 13 | 49.937 | 1.42 | 2.1041 / 17.018 | element 6 |
| 14 | -38.286 | 0.7 | 2.0006 / 25.458 | element 7 |
| 15 | 4.55 | 2.37 | 1.437 / 95.1004 | element 8 |
| 16 | 21.443 | 0.15 | air |  |
| 17 | 7 | 2.51 | 1.6889 / 31.1605 | element 9, asphere |
| 18 | 17.5 | d18 | air | asphere |
| 19 | infinity | 1.1 | 1.523 / 58.5876 |  |
| 20 | infinity | 2.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.02E-05 | 6.35E-07 | -3E-08 | 3.07E-10 |
| 9 | -0.7914 | -2.58E-05 | -8.64E-07 | 1.58E-08 | -4.23E-10 |
| 10 | 0 | 1.12E-04 | -1.38E-06 | 3.76E-08 | -4.97E-10 |
| 17 | 1.3942 | -8.49E-04 | -4.95E-05 | -1.36E-06 | -7.65E-08 |
| 18 | 0 | 4.04E-05 | -2.88E-05 | -3.65E-06 | 1.48E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.94 | mm | 0.0118 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
