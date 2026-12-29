# Zoom lens, 6 elements, 4.98 to 13.46 mm, f/3.2 to 5.4

- lens: US7054072B2/table-3
- source: US7054072B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.98 to 13.46
- f_number: 3.2 to 5.4
- half_field_deg: 32.25 to 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 4.98 to 13.46 mm at f/3.2 to 5.4, with a half field of 32.25
to 12.45 degrees. The table gives 3 positions.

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
| 1 | 4.98 | 3.2 | 32.25 | 9.186 | 6.086 |
| 2 | 8.23 | 4 | 20.1 | 3.9 | 8.625 |
| 3 | 13.46 | 5.4 | 12.45 | 0.741 | 12.781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.866 | 1 | 1.80025 / 40.8 | element 1 |
| 2 | 3.675 | 1.54 | air | asphere |
| 3 | 6.652 | 1.289 | 1.84666 / 23.785 | element 2 |
| 4 | 15.106 | d4 | air |  |
| 5 | 4.059 | 1.264 | 1.56627 / 71.32 | element 3, asphere |
| 6 | -33.691 | 0.212 | air | asphere |
| 7 | 4.176 | 0.96 | 1.62041 / 60.344 | element 4 |
| 8 | 9.893 | 0.4 | 2.08165 / 30.288 | element 5 |
| 9 | 3.221 | 0.59 | air |  |
| 10 | 65.849 | 0.904 | 1.67407 / 55 | element 6 |
| 11 | -11.371 | d11 | air | asphere |
| 12 | infinity | 0.591 | 1.5 / 64 |  |
| 13 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.4886 | 7.311E-03 | -4.7308E-04 | 3.2016E-05 | -1.0426E-06 |
| 5 | -1 | -7.4662E-05 | 1.8056E-04 | -2.9815E-05 | -7.4888E-06 |
| 6 | 16.4777 | -5.4804E-04 | 2.8592E-04 | -9.7459E-05 | -9.7829E-07 |
| 11 | 8.00044 | 2.0569E-03 | 3.8219E-04 | -6.9746E-05 | 2.8466E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.53 | mm | 0.0301 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.23 | mm | 0.0329 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.069 | mm | 0.0403 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 13.46 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.225 | mm | 0.0569 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_3` (calculated 14.1484): printed 14.225 is d11 + plate/n + last space;
  paraxial focus of the printed data is 14.148.
