# Zoom lens, 8 elements, 6.24 to 36.16 mm, f/2.88 to 6.06

- lens: US7126762B2/example-2
- source: US7126762B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.24 to 36.16
- f_number: 2.88 to 6.06
- half_field_deg: 31.25 to 5.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device, and camera". It has 8 elements and 3 aspheric surfaces. The focal length is 6.24 to 36.16 mm
at f/2.88 to 6.06, with a half field of 31.25 to 5.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.24 | 2.88 | 31.25 | 0.7 | 20.187 | 5.915 | 4.32 | 1.104429 |
| 2 | 15.27 | 3.83 | 13.2 | 6.421 | 7.561 | 12.922 | 5.211 | 1.088168 |
| 3 | 36.16 | 6.06 | 5.65 | 9.988 | 1.3 | 29.736 | 4.434 | 1.085497 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.815 | 2.5 | 1.6968 / 55.48 | element 1 |
| 2 | -261.094 | d2 | air |  |
| 3 | 95.152 | 0.9 | 1.8061 / 33.27 | element 2 |
| 4 | 8.188 | 2.704 | air |  |
| 5 | -320.778 | 1.1 | 1.60602 / 57.44 | element 3, asphere |
| 6 | 8.503 | 0.72 | air | asphere |
| 7 | 10.583 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 49.402 | d8 | air |  |
| 9 | infinity | 0.81 | air | stop |
| 10 | 6.633 | 1.62 | 1.6968 / 55.48 | element 5 |
| 11 | infinity | 0.875 | air |  |
| 12 | 9.18 | 1.71 | 1.66547 / 55.18 | element 6, asphere |
| 13 | -1348.198 | 0.54 | 1.80518 / 25.46 | element 7 |
| 14 | 4.957 | d14 | air |  |
| 15 | 11.676 | 1.935 | 1.8061 / 40.73 | element 8 |
| 16 | 108.41 | d16 | air |  |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.30261E-04 | 1.79179E-05 | -2.89278E-07 | 1.89017E-09 |
| 6 | 0 | -6.46217E-04 | 2.15716E-05 | -4.03219E-07 | 2.95978E-09 |
| 12 | 0 | -6.20192E-04 | -1.83542E-05 | -5.66499E-07 | 1.47856E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.24 | mm | 0.025 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.27 | mm | 0.0611 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 36.16 | mm | 0.145 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
