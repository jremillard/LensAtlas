# Zoom lens, 9 elements, 2.94 to 11.38 mm, f/1.26 to 3.1

- lens: US9753263B2/embodiment-1
- source: US9753263B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.94 to 11.38
- f_number: 1.26 to 3.1
- half_field_deg: 35.05 to 8.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 5
aspheric surfaces. The focal length is 2.94 to 11.38 mm at f/1.26 to 3.1, with a half field of 35.05
to 8.49 degrees. The table gives 2 positions.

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
| 1 | 2.94 | 1.26 | 35.055 | 13.64 | 10.2 | 1.65 |
| 2 | 11.38 | 3.1 | 8.495 | 3.06 | 0.55 | 11.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.236 | 0.8 | 2.001 / 29.134 | element 1 |
| 2 | 6.684 | 6.28 | air |  |
| 3 | -15.926 | 0.65 | 1.5928 / 68.6244 | element 2 |
| 4 | 15.926 | 1.89 | 2.0027 / 19.317 | element 3 |
| 5 | 150.122 | d5 | air | asphere |
| 6 | infinity | 0.21 | 1.518 / 74.6 |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | d8 | air |  |
| 9 | 8.224 | 2.7 | 1.5533 / 71.6846 | element 4, asphere |
| 10 | 82.322 | 0.15 | air | asphere |
| 11 | 8.35 | 3.48 | 1.437 / 95.1004 | element 5 |
| 12 | -28.784 | 0.15 | air |  |
| 13 | 27.905 | 1.54 | 2.1041 / 17.018 | element 6 |
| 14 | -44.844 | 0.6 | 2.0006 / 25.458 | element 7 |
| 15 | 4.8 | 2.88 | 1.437 / 95.1004 | element 8 |
| 16 | -21.523 | 0.15 | air |  |
| 17 | 10.91 | 2.08 | 2.0017 / 19.324 | element 9, asphere |
| 18 | 10.625 | d18 | air | asphere |
| 19 | infinity | 1.3 | 1.523 / 58.5876 |  |
| 20 | infinity | 2.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.59E-05 | 3.72E-07 | -1.36E-08 | 4.51E-11 |
| 9 | -0.2738 | -2.14E-05 | -3.11E-06 | 7.31E-08 | -1.43E-09 |
| 10 | 0 | 2.61E-04 | -2.88E-06 | 8.04E-08 | -1.11E-09 |
| 17 | 0.1393 | -9.01E-04 | -7.65E-05 | 5.69E-07 | -1.59E-07 |
| 18 | 0 | -1.07E-03 | -1.09E-04 | 2.01E-06 | 3.14E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.38 | mm | 0.0455 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
