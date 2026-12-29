# Zoom lens, 6 elements, 4.83 to 13.05 mm, f/3.11 to 5.11

- lens: US7054072B2/table-5
- source: US7054072B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.83 to 13.05
- f_number: 3.11 to 5.11
- half_field_deg: 33.11 to 12.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 4.83 to 13.05 mm at f/3.11 to 5.11, with a half field of
33.11 to 12.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 4.83 | 3.11 | 33.11 | 9.464 | 5.809 |
| 2 | 8.07 | 3.89 | 20.41 | 3.9 | 8.279 |
| 3 | 13.05 | 5.11 | 12.81 | 0.725 | 12.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.5771 | 1 | 1.80025 / 40.8 | element 1 |
| 2 | 3.6598 | 1.523 | air | asphere |
| 3 | 6.3478 | 1.264 | 1.84666 / 23.79 | element 2 |
| 4 | 13.0856 | d4 | air |  |
| 5 | 4.2369 | 1.258 | 1.56627 / 71.32 | element 3, asphere |
| 6 | -28.4172 | 0.15 | air | asphere |
| 7 | 4.1515 | 1.083 | 1.48749 / 70.44 | element 4 |
| 8 | -139.1604 | 0.4 | 1.8061 / 33.27 | element 5 |
| 9 | 3.6852 | 0.609 | air |  |
| 10 | -49.5235 | 0.872 | 1.67407 / 55 | element 6 |
| 11 | -10.236 | d11 | air | asphere |
| 12 | infinity | 0.591 | 1.5 / 64 |  |
| 13 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.4886 | 7.311E-03 | -4.7308E-04 | 3.2015E-05 | -1.0426E-06 |
| 5 | -1.096 | 0 | 2.5755E-04 | -7.7718E-05 | -1.0822E-07 |
| 6 | -13.769 | -7.7187E-04 | 3.4108E-04 | -1.4188E-04 | 7.4981E-06 |
| 11 | 8.00044 | 2.0569E-03 | 3.8219E-04 | -6.9746E-05 | 2.8466E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.83 | mm | 0.0193 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.253 | mm | 0.029 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.07 | mm | 0.0323 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.723 | mm | 0.0389 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 13.05 | mm | 0.0522 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.574 | mm | 0.0543 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_1` (calculated 7.28205): printed 7.253 is d11 + plate/n + last space;
  paraxial focus is 7.282.
