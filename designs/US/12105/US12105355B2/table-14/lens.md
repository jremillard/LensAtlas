# Wide-angle lens, 9 elements, 5.3 mm, f/3

- lens: US12105355B2/table-14
- source: US12105355B2
- example: Table 14, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.3
- f_number: 3
- half_field_deg: 79.73
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Wide-angle lens assembly".
It has 9 elements and 6 aspheric surfaces. The focal length is 5.3 mm at f/3, with a half field of
79.73 degrees.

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
- Half field: 79.726 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.59 | 0.8 | 1.91 / 35.25 | element 1 |
| 2 | 9.08 | 2.74 | air |  |
| 3 | 14.2 | 0.7 | 1.88 / 40.77 | element 2 |
| 4 | 6.82 | 5.02 | air |  |
| 5 | -24.04 | 8.63 | 1.52 / 64.05 | element 3, asphere |
| 6 | -9 | 0.1 | air | asphere |
| 7 | 9.3 | 2.81 | 1.71 / 29.67 | element 4, asphere |
| 8 | 12.04 | 4.06 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 41.27 | 1.67 | 1.5 / 81.61 | element 5 |
| 11 | -10.01 | 0.5 | air |  |
| 12 | 10.19 | 2.29 | 1.5 / 81.61 | element 6 |
| 13 | -7.92 | 0.6 | 1.85 / 23.78 | element 7 |
| 14 | 32.85 | 1.37 | air |  |
| 15 | -12.72 | 1.4 | 1.81 / 40.25 | element 8, asphere |
| 16 | -7.19 | 1.61 | air | asphere |
| 17 | -5.69 | 0.8 | 1.85 / 23.78 | element 9 |
| 18 | -9.03 | 2 | air |  |
| 19 | infinity | 0.3 | 1.52 / 64.17 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.5 | 1.52 / 64.17 |  |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 11.78259 | 2.7E-05 | -6.49E-07 | 2.32E-08 |
| 6 | 0 | 2.72E-04 | -2.43E-06 | 2.2E-08 |
| 7 | 0 | -7.49E-05 | 3.05E-06 | 4.2E-08 |
| 8 | 0 | -2.59E-04 | 1.52E-05 | 1.72E-07 |
| 15 | 0 | -6.47E-04 | -2.17E-05 | 3.86E-07 |
| 16 | 0 | -3.55E-04 | -1.67E-05 | 4.51E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.4 | mm | 0.123 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.5 | mm | 0.124 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.2 | mm | 0.186 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.9 | mm | 0.319 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.3 | mm | 0.13 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.3 | mm | 0.0744 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00014 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 18.4 | mm | 0.147 | printed | TABLE-US-00014 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -20.3 | mm | 0.162 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element4` (calculated 40.3681): index printed to two decimals (1.71), too
  coarse for f4=39.9 (calc 40.37).
