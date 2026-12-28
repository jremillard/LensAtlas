# Zoom lens, 9 elements, 2.94 to 11.38 mm, f/1.26 to 3.11

- lens: US9753263B2/embodiment-2
- source: US9753263B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.94 to 11.38
- f_number: 1.26 to 3.11
- half_field_deg: 34.9 to 8.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 5
aspheric surfaces. The focal length is 2.94 to 11.38 mm at f/1.26 to 3.11, with a half field of 34.9
to 8.52 degrees. The table gives 2 positions.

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
| 1 | 2.94 | 1.26 | 34.9 | 13.54 | 10.6 | 1.65 |
| 2 | 11.38 | 3.11 | 8.52 | 3.15 | 0.55 | 11.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.489 | 0.8 | 2.001 / 29.134 | element 1 |
| 2 | 6.651 | 6.28 | air |  |
| 3 | -17.055 | 0.6 | 1.5928 / 68.6244 | element 2 |
| 4 | 13.982 | 2.34 | 2.0017 / 19.324 | element 3 |
| 5 | 70.048 | d5 | air | asphere |
| 6 | infinity | 0.21 | 1.518 / 74.6 |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | d8 | air |  |
| 9 | 8.091 | 3.09 | 1.5533 / 71.6846 | element 4, asphere |
| 10 | 550 | 0.15 | air | asphere |
| 11 | 8.836 | 3.52 | 1.437 / 95.1004 | element 5 |
| 12 | -25.468 | 0.2 | air |  |
| 13 | 47.86 | 1.55 | 2.1041 / 17.018 | element 6 |
| 14 | -26.213 | 0.6 | 2.0006 / 25.458 | element 7 |
| 15 | 4.55 | 2.68 | 1.437 / 95.1004 | element 8 |
| 16 | 86.028 | 0.15 | air |  |
| 17 | 5.857 | 2.08 | 1.6889 / 31.1605 | element 9, asphere |
| 18 | 9.006 | d18 | air | asphere |
| 19 | infinity | 1.3 | 1.523 / 58.5876 |  |
| 20 | infinity | 2.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.07E-05 | 1.11E-07 | -4.82E-09 | -1.53E-10 |
| 9 | -0.6403 | -6.34E-05 | -6.02E-07 | 1.05E-09 | -3.67E-10 |
| 10 | 0 | 7.01E-05 | 9.64E-08 | -1.61E-09 | -8.88E-11 |
| 17 | -0.4246 | -1.35E-04 | -3.7E-05 | -9.13E-07 | -1.23E-07 |
| 18 | 0 | 1.63E-04 | -2.88E-05 | -7.71E-06 | 2.12E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.94 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.38 | mm | 0.0455 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
