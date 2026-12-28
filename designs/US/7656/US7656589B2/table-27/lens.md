# Zoom lens, 11 elements, 4.7 to 45.02 mm, f/2.85 to 4.34

- lens: US7656589B2/table-27
- source: US7656589B2
- example: Table 27, TABLE-US-00027 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 45.02
- f_number: 2.85 to 4.34
- half_field_deg: 35.79 to 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.7 to 45.02 mm at f/2.85 to 4.34,
with a half field of 35.79 to 4.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.85 | 35.79 | 0.7 | 20 | 7.151 | 0.98 | 0.877333 |
| 2 | 14.53 | 4.03 | 12.68 | 7.776 | 7.722 | 11.985 | 8.995 | 0.847602 |
| 3 | 45.02 | 4.34 | 4.18 | 17.183 | 0.914 | 16.021 | 10.24 | 0.878617 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.564 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 21.94 | 3.7 | 1.48749 / 70.4 | element 2 |
| 3 | 2505.637 | 0.15 | air |  |
| 4 | 24.279 | 2.7 | 1.7725 / 49.6 | element 3 |
| 5 | 103.342 | d5 | air |  |
| 6 | 165.901 | 0.63 | 1.83481 / 42.7 | element 4 |
| 7 | 5.757 | 3.131 | air |  |
| 8 | -11.201 | 0.72 | 1.60602 / 57.5 | element 5, asphere |
| 9 | 23.015 | 0.308 | air |  |
| 10 | 19.37 | 1.5 | 1.84666 / 23.8 | element 6 |
| 11 | -33.544 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 8.412 | 1.94 | 1.8061 / 40.7 | element 7 |
| 14 | 563.015 | 1.884 | air |  |
| 15 | 10.255 | 2 | 1.66547 / 55.2 | element 8, asphere |
| 16 | -9.712 | 0.58 | 1.80518 / 25.5 | element 9 |
| 17 | 6.318 | d17 | air |  |
| 18 | 10.579 | 1.6 | 1.51835 / 70.4 | element 10, asphere |
| 19 | 42.609 | d19 | air |  |
| 20 | 7.558 | 2 | 1.48749 / 70.4 | element 11 |
| 21 | 33.375 | 2.229 | air |  |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.71E-04 | 7.89E-06 | -2.84E-07 | 4.82E-09 |
| 15 | 0 | -4.24E-04 | -7.49E-06 | -2.33E-07 | -1.23E-09 |
| 18 | 0 | -3.96E-05 | 1.92E-06 | -9.87E-08 | 1.68E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_2 | focal length | position 2 | 14.53 | mm | 0.0581 | printed | TABLE-US-00027 or the text next to it |
| f_3 | focal length | position 3 | 45.02 | mm | 0.18 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
