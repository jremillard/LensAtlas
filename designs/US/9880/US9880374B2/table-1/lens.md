# Zoom lens, 19 elements, 71.847 to 194.907 mm, f/4.12

- lens: US9880374B2/table-1
- source: US9880374B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.847 to 194.907
- f_number: 4.12
- half_field_deg: 15.9 to 5.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 19
elements and 2 aspheric surfaces. The focal length is 71.847 to 194.907 mm at f/4.12, with a half
field of 15.9 to 5.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d7 | d14 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.847 | 4.12 | 15.9 | 2 | 2 | 19.417 | 6.818 | 6.412 |
| 2 | 119.965 | 4.12 | 9.349 | 31.533 | 11.136 | 10.281 | 6.598 | 6.632 |
| 3 | 194.907 | 4.12 | 5.764 | 49.221 | 19.417 | 2 | 3 | 10.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 2 | 1.834 / 37.35 | element 1 |
| 2 | 57.239 | 9.276 | 1.497 / 81.61 | element 2 |
| 3 | 320.539 | 0.2 | air |  |
| 4 | 73.168 | 8.392 | 1.437 / 95.1 | element 3 |
| 5 | -3965.989 | d5 | air |  |
| 6 | 1541.496 | 2.39 | 1.8467 / 23.78 | element 4 |
| 7 | -170.858 | d7 | air |  |
| 8 | 492.161 | 1.2 | 1.8348 / 42.72 | element 5 |
| 9 | 27.046 | 2.455 | air |  |
| 10 | 36.916 | 1.2 | 1.5168 / 64.2 | element 6 |
| 11 | 21.061 | 3.879 | 1.7618 / 26.61 | element 7 |
| 12 | 68.978 | 2.509 | air |  |
| 13 | -44.669 | 1.2 | 1.9004 / 37.37 | element 8 |
| 14 | -332.526 | d14 | air |  |
| 15 | 56.572 | 3.085 | 1.9108 / 35.25 | element 9 |
| 16 | -211.213 | 2 | air |  |
| 17 | infinity | 12.559 | air | stop |
| 18 | 34.445 | 5.018 | 1.497 / 81.61 | element 10 |
| 19 | -32.165 | 1.5 | 1.9212 / 23.96 | element 11 |
| 20 | 41.507 | 2.918 | air |  |
| 21 | 44.633 | 3.964 | 1.5831 / 59.46 | element 12, asphere |
| 22 | -63.99 | 4.011 | air | asphere |
| 23 | 140.427 | 3.065 | 2.0006 / 25.46 | element 13 |
| 24 | -71.525 | d24 | air |  |
| 25 | 54.961 | 2.899 | 1.8467 / 23.78 | element 14 |
| 26 | -211.629 | 1 | 1.9108 / 35.25 | element 15 |
| 27 | 21.897 | 3.828 | air |  |
| 28 | -45.718 | 1.2 | 1.497 / 81.61 | element 16 |
| 29 | -96.685 | d29 | air |  |
| 30 | 186.962 | 4.049 | 1.8467 / 23.78 | element 17 |
| 31 | -69.978 | 0.2 | air |  |
| 32 | 65.001 | 1.5 | 1.8348 / 42.72 | element 18 |
| 33 | 35.194 | 6.473 | air |  |
| 34 | -24.851 | 1.5 | 1.8467 / 23.78 | element 19 |
| 35 | -30.996 | 24.383 | air |  |
| 36 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 37 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -6.1788E-06 | -3.7337E-08 | 3.3864E-10 | -1.2294E-12 |
| 22 | 0 | 1.5086E-06 | -4.6567E-08 | 3.3627E-10 | -1.2105E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.847 | mm | 0.287 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 27.03 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.9 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 119.965 | mm | 0.48 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 27.03 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.349 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 194.907 | mm | 0.78 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 27.03 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.764 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
