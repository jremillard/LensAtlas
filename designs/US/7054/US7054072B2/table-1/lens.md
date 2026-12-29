# Zoom lens, 6 elements, 5 to 13.5 mm, f/3.22 to 5.39

- lens: US7054072B2/table-1
- source: US7054072B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 13.5
- f_number: 3.22 to 5.39
- half_field_deg: 32.15 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 5 to 13.5 mm at f/3.22 to 5.39, with a half field of 32.15 to
12.4 degrees. The table gives 3 positions.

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
| 1 | 5 | 3.22 | 32.15 | 9.18 | 6.578 |
| 2 | 8.24 | 4.04 | 20.05 | 3.9 | 9.104 |
| 3 | 13.5 | 5.39 | 12.4 | 0.725 | 13.255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.8657 | 1 | 1.80025 / 40.8 | element 1 |
| 2 | 3.6748 | 1.557 | air | asphere |
| 3 | 6.6658 | 1.268 | 1.84666 / 23.785 | element 2 |
| 4 | 15.1935 | d4 | air |  |
| 5 | 4.0754 | 1.264 | 1.56907 / 71.315 | element 3, asphere |
| 6 | -34.1334 | 0.212 | air | asphere |
| 7 | 4.1351 | 0.967 | 1.62041 / 60.344 | element 4 |
| 8 | 9.9538 | 0.4 | 2.08165 / 30.288 | element 5 |
| 9 | 3.1948 | 0.585 | air |  |
| 10 | 66.3961 | 0.904 | 1.67407 / 55 | element 6 |
| 11 | -11.3711 | d11 | air | asphere |
| 12 | infinity | 0.38 | 1.54892 / 69.759 |  |
| 13 | infinity | 0.7 | air | to the image |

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
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.523 | mm | 0.0301 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.24 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.049 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.5 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.201 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
