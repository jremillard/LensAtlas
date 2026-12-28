# Zoom lens, 9 elements, 6.34 to 36.82 mm, f/2.87 to 4.88

- lens: US7126762B2/example-1
- source: US7126762B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.34 to 36.82
- f_number: 2.87 to 4.88
- half_field_deg: 30.55 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device, and camera". It has 9 elements and 3 aspheric surfaces. The focal length is 6.34 to 36.82 mm
at f/2.87 to 4.88, with a half field of 30.55 to 5.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.34 | 2.87 | 30.55 | 0.7 | 19.619 | 5.149 | 4.025 | 1.104066 |
| 2 | 15.49 | 3.46 | 13.1 | 11.151 | 7.391 | 8.458 | 5.366 | 1.099404 |
| 3 | 36.82 | 4.88 | 5.5 | 18.059 | 1.3 | 19.026 | 3.906 | 1.090618 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.591 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 19.732 | 2.7 | 1.7725 / 49.65 | element 2 |
| 3 | 186.014 | d3 | air |  |
| 4 | 30.265 | 1 | 1.8061 / 33.27 | element 3 |
| 5 | 7.881 | 2.935 | air |  |
| 6 | -98.093 | 1.1 | 1.66547 / 55.18 | element 4, asphere |
| 7 | 8.517 | 0.72 | air | asphere |
| 8 | 10.136 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | 51.123 | d9 | air |  |
| 10 | infinity | 0.81 | air | stop |
| 11 | 6.485 | 1.62 | 1.6968 / 55.48 | element 6 |
| 12 | 452.791 | 1.046 | air |  |
| 13 | 9.073 | 1.71 | 1.66547 / 55.18 | element 7, asphere |
| 14 | -203.752 | 0.63 | 1.80518 / 25.46 | element 8 |
| 15 | 4.878 | d15 | air |  |
| 16 | 10.677 | 1.935 | 1.7433 / 49.23 | element 9 |
| 17 | 89.181 | d17 | air |  |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.4719E-04 | 1.76015E-05 | -2.59332E-07 | 1.2308E-09 |
| 7 | 0 | -5.11326E-04 | 1.95818E-05 | -2.67476E-07 | 2.15864E-10 |
| 13 | 0 | -7.06626E-04 | -2.2576E-05 | -9.09153E-07 | 4.13444E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.49 | mm | 0.062 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 36.82 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
