# Zoom lens, 19 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-1
- source: US9915811B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 19 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | not given | 24.418 | 4.73 | 23.162 | 66.645154 |
| 2 | 35 | 4.6 | not given | 15.585 | 9.698 | 15.301 | 74.506711 |
| 3 | 43.87 | 4.6 | not given | 8.631 | 17.061 | 5.816 | 83.992219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.143 | 2.68 | 1.755 / 52.3 | element 1 |
| 2 | 27.2 | 0.28 | 1.52972 / 42.7 | element 2 |
| 3 | 23.398 | 9.81 | air | asphere |
| 4 | 94.152 | 1.65 | 1.72916 / 54.7 | element 3 |
| 5 | 33.886 | 8.63 | air |  |
| 6 | -111.219 | 2 | 1.618 / 63.4 | element 4 |
| 7 | 46.602 | 6.05 | air |  |
| 8 | 53.98 | 7.5 | 1.59551 / 39.2 | element 5 |
| 9 | -137.448 | d9 | air |  |
| 10 | 49.645 | 3.98 | 1.57501 / 41.5 | element 6 |
| 11 | 193.56 | 1.82 | air |  |
| 12 | 89.353 | 1.5 | 1.8061 / 33.3 | element 7 |
| 13 | 28.082 | 7.08 | 1.51633 / 64.1 | element 8 |
| 14 | -120.51 | 5.863 | air |  |
| 15 | 90.623 | 3.4 | 1.48749 / 70.2 | element 9 |
| 16 | -144.997 | 1.73 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -137.164 | 1.5 | 1.816 / 46.6 | element 10 |
| 19 | 32.237 | 4.12 | 1.68893 / 31.1 | element 11 |
| 20 | -163.68 | 1.64 | air |  |
| 21 | -131.661 | 1.5 | 1.834 / 37.2 | element 12 |
| 22 | 713.414 | 0.3 | air |  |
| 23 | 77.167 | 1.67 | 1.54814 / 45.8 | element 13 |
| 24 | 92.6 | d24 | air |  |
| 25 | 34.439 | 5.59 | 1.8 / 29.9 | element 14 |
| 26 | -5000 | 1.5 | 1.801 / 35 | element 15 |
| 27 | 21.95 | 11.54 | 1.497 / 81.6 | element 16 |
| 28 | -58.8 | 0.75 | air |  |
| 29 | -3241.071 | 0.2 | 1.52972 / 42.7 | element 17, asphere |
| 30 | -3241.071 | 1.5 | 1.834 / 37.2 | element 18 |
| 31 | 33.728 | 7.98 | 1.48749 / 70.2 | element 19 |
| 32 | -77.015 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.017E-06 | -1.883E-10 | 1.208E-12 | -3.174E-15 |
| 29 | 0 | -3.441E-06 | 1.181E-09 | -3.217E-12 | 3.495E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.64 | mm | 0.267 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.5 | mm | 0.298 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 83.99 | mm | 0.336 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
