# Zoom lens, 20 elements, 71.778 to 146.226 mm, f/4.12

- lens: US9880374B2/embodiment-2
- source: US9880374B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.778 to 146.226
- f_number: 4.12
- half_field_deg: 16.05 to 7.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 20
elements and 2 aspheric surfaces. The focal length is 71.778 to 146.226 mm at f/4.12, with a half
field of 16.05 to 7.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d15 |
|---|---|---|---|---|---|---|
| 1 | 71.778 | 4.12 | 16.052 | 4.477 | 2 | 10.004 |
| 2 | 100.01 | 4.12 | 11.265 | 26.116 | 4.884 | 7.121 |
| 3 | 146.226 | 4.12 | 7.662 | 38.094 | 10.004 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.195 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 53.836 | 8.857 | 1.497 / 81.61 | element 2 |
| 3 | 1361.666 | 0.2 | air |  |
| 4 | 80.735 | 7.575 | 1.437 / 95.1 | element 3 |
| 5 | -245.237 | d5 | air |  |
| 6 | -187.353 | 1.5 | 1.8 / 29.84 | element 4 |
| 7 | 32.151 | 4.633 | 1.9537 / 32.32 | element 5 |
| 8 | -156.561 | d8 | air |  |
| 9 | -1002.391 | 1.2 | 1.8348 / 42.72 | element 6 |
| 10 | 24.352 | 3.225 | air |  |
| 11 | 26.61 | 4.074 | 1.9212 / 23.96 | element 7 |
| 12 | -101.611 | 1.2 | 1.8061 / 40.73 | element 8 |
| 13 | 35.117 | 2.923 | air |  |
| 14 | -35.554 | 1.233 | 1.9004 / 37.37 | element 9 |
| 15 | -570.719 | d15 | air |  |
| 16 | 59.462 | 3.163 | 1.9108 / 35.25 | element 10 |
| 17 | -90.336 | 2 | air |  |
| 18 | infinity | 8.042 | air | stop |
| 19 | 32.198 | 5.422 | 1.497 / 81.61 | element 11 |
| 20 | -31.031 | 1.5 | 1.9212 / 23.96 | element 12 |
| 21 | 41.197 | 2.953 | air |  |
| 22 | 42.146 | 4.358 | 1.5831 / 59.46 | element 13, asphere |
| 23 | -44.94 | 7.002 | air | asphere |
| 24 | 134.487 | 2.649 | 2.0006 / 25.46 | element 14 |
| 25 | -86.916 | 3.524 | air |  |
| 26 | 49.222 | 4.127 | 1.8467 / 23.78 | element 15 |
| 27 | -93.877 | 1 | 1.9108 / 35.25 | element 16 |
| 28 | 25 | 1.805 | air |  |
| 29 | 132.747 | 1 | 1.9108 / 35.25 | element 17 |
| 30 | 46.194 | 9.428 | air |  |
| 31 | 99.159 | 4.553 | 1.6477 / 33.84 | element 18 |
| 32 | -61.91 | 0.388 | air |  |
| 33 | 221.563 | 5.513 | 1.497 / 81.61 | element 19 |
| 34 | -26.088 | 1.2 | 1.6385 / 55.45 | element 20 |
| 35 | 56.87 | 31.77 | air |  |
| 36 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 37 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -8.4644E-06 | -1.3698E-08 | 1.9828E-10 | -9.3027E-13 |
| 23 | 0 | 2.1489E-06 | -2.695E-08 | 2.2427E-10 | -1.0171E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.778 | mm | 0.287 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 34.416 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.052 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 100.01 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 34.416 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.265 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 146.226 | mm | 0.585 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 34.416 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.662 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
