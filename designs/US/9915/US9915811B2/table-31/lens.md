# Zoom lens, 19 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-31
- source: US9915811B2
- example: Table 31, TABLE-US-00031 in text.md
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
| 1 | 28.7 | 4.6 | not given | 23.915 | 4.86 | 22.782 | 65.9128 |
| 2 | 35 | 4.6 | not given | 14.684 | 9.856 | 15.198 | 73.497638 |
| 3 | 43.87 | 4.6 | not given | 7.308 | 17.084 | 5.82 | 82.875631 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.727 | 2.45 | 1.7725 / 49.6 | element 1 |
| 2 | 27.2 | 0.22 | 1.52972 / 42.7 | element 2 |
| 3 | 23.089 | 7.83 | air | asphere |
| 4 | 51.924 | 1.65 | 1.788 / 47.4 | element 3 |
| 5 | 29.458 | 9.41 | air |  |
| 6 | -81.49 | 2.2 | 1.603 / 65.5 | element 4 |
| 7 | 48.108 | 5.89 | air |  |
| 8 | 53.263 | 8.83 | 1.56732 / 42.8 | element 5 |
| 9 | -124.7 | d9 | air |  |
| 10 | 53.667 | 3.82 | 1.56732 / 42.8 | element 6 |
| 11 | 233.446 | 2.18 | air |  |
| 12 | 136.379 | 1.5 | 1.8 / 29.9 | element 7 |
| 13 | 28.377 | 6.77 | 1.58144 / 40.7 | element 8 |
| 14 | -144.954 | 6.288 | air |  |
| 15 | 80.815 | 3.55 | 1.497 / 81.6 | element 9 |
| 16 | -129.303 | 1.68 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -105.215 | 1.5 | 1.83481 / 42.7 | element 10 |
| 19 | 29.032 | 4.52 | 1.72047 / 34.7 | element 11 |
| 20 | -104.092 | 1.27 | air |  |
| 21 | -185.193 | 1.5 | 1.834 / 37.2 | element 12 |
| 22 | 79.688 | 0.83 | air |  |
| 23 | 65.796 | 2.17 | 1.80518 / 25.4 | element 13 |
| 24 | 191.711 | d24 | air |  |
| 25 | 35.493 | 5.48 | 1.834 / 37.2 | element 14 |
| 26 | -5000 | 1.5 | 1.8044 / 39.6 | element 15 |
| 27 | 21.95 | 11.71 | 1.497 / 81.6 | element 16 |
| 28 | -55.545 | 0.86 | air |  |
| 29 | -3241.954 | 0.2 | 1.52972 / 42.7 | element 17, asphere |
| 30 | -3241.954 | 1.5 | 1.834 / 37.2 | element 18 |
| 31 | 34.353 | 7.59 | 1.48749 / 70.2 | element 19 |
| 32 | -95.291 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.782E-06 | -1.128E-10 | 2.056E-13 | -1.99E-15 |
| 29 | 0 | -3.454E-06 | 9.235E-10 | -1.297E-12 | 3.435E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.91 | mm | 0.264 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.5 | mm | 0.294 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.88 | mm | 0.332 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
