# Zoom lens, 20 elements, 16.48 to 43.7 mm, f/2.9

- lens: US7301711B2/table-1
- source: US7301711B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 43.7
- f_number: 2.9
- half_field_deg: 42.1 to 18.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fast zoom lens system". It has 20 elements and 3
aspheric surfaces. The focal length is 16.48 to 43.7 mm at f/2.9, with a half field of 42.1 to 18.1
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d17 | d27 | d36 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42.1 | 2.6 | 19.3 | 5.27 | 39.125714 |
| 2 | 28 | 2.9 | 27.1 | 17.28 | 8.53 | 3.27 | 50.626546 |
| 3 | 43.7 | 2.9 | 18.1 | 31.46 | 3 | 2 | 62.009015 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.039 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 83.127 | 6.18 | 1.713 / 53.9 | element 2 |
| 3 | 405.538 | 0.2 | air |  |
| 4 | 62.576 | 4.56 | 1.7725 / 49.6 | element 3 |
| 5 | 115.537 | d5 | air |  |
| 6 | 65.59 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 7 | 52.077 | 1.5 | 1.83476 / 42.7 | element 5 |
| 8 | 14.39 | 4.98 | air |  |
| 9 | 72.874 | 1.3 | 1.82036 / 38.2 | element 6 |
| 10 | 34.77 | 2.67 | air |  |
| 11 | -110.243 | 1.3 | 1.83351 / 42.9 | element 7 |
| 12 | 39.111 | 0.1 | air |  |
| 13 | 27.17 | 6.02 | 1.83499 / 30.2 | element 8 |
| 14 | -53.596 | 1.01 | air |  |
| 15 | -27.209 | 1.2 | 1.80401 / 46.6 | element 9 |
| 16 | 34.64 | 2.82 | 1.80518 / 25.4 | element 10 |
| 17 | -90.965 | d17 | air |  |
| 18 | infinity | 1.1 | air | stop in the patent, stop |
| 19 | 72.668 | 2.84 | 1.497 / 81.6 | 18 in the patent, element 11 |
| 20 | -646.101 | 0.2 | air | 19 in the patent |
| 21 | 32.05 | 0.1 | 1.52972 / 42.7 | 20 in the patent, element 12, asphere |
| 22 | 31.381 | 2.9 | 1.48749 / 70.2 | 21 in the patent, element 13 |
| 23 | 98.943 | 0.4 | air | 22 in the patent |
| 24 | 33.974 | 5.09 | 1.48749 / 70.2 | 23 in the patent, element 14 |
| 25 | -106.785 | 2.44 | air | 24 in the patent |
| 26 | -29.027 | 1.4 | 1.834 / 37.2 | 25 in the patent, element 15 |
| 27 | 103.423 | d27 | air | 26 in the patent |
| 28 | 43.329 | 6.56 | 1.48749 / 70.2 | 27 in the patent, element 16 |
| 29 | -33.479 | 0.5 | air | 28 in the patent |
| 30 | 71.964 | 4.14 | 1.497 / 81.6 | 29 in the patent, element 17 |
| 31 | -58.267 | 1.2 | 1.80518 / 25.4 | 30 in the patent, element 18 |
| 32 | -285.379 | 0.61 | air | 31 in the patent |
| 33 | -691.111 | 1.2 | 1.80804 / 33.2 | 32 in the patent, element 19 |
| 34 | 463.219 | 0.93 | air | 33 in the patent |
| 35 | infinity | 3 | 1.69806 / 54.1 | 34 in the patent, element 20, asphere |
| 36 | -56.873 | d36 | air | 35 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 9.8737E-06 | -9.0407E-09 | 1.5467E-11 |
| 21 | 0 | 1.9799E-06 | 1.8122E-08 | 0 |
| 35 | 0 | -1.5624E-05 | -1.3496E-08 | -2.58E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.12 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.62 | mm | 0.202 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62 | mm | 0.248 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
