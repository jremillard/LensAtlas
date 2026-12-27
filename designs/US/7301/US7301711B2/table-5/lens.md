# Zoom lens, 18 elements, 16.48 to 48.5 mm

- lens: US7301711B2/table-5
- source: US7301711B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fast zoom lens system". It has 18 elements and 3
aspheric surfaces. The focal length is 16.48 to 48.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d17 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | not given | not given | 3.1 | 22.5 | 6.17 | 39.11724 |
| 2 | 29.61 | not given | not given | 16.99 | 9.55 | 3.2 | 53.830617 |
| 3 | 48.5 | not given | not given | 37.9 | 4.1 | 2 | 65.500857 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.232 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 91.109 | 5.8 | 1.713 / 53.9 | element 2 |
| 3 | 415.826 | 0.2 | air |  |
| 4 | 70.179 | 4.48 | 1.7725 / 49.6 | element 3 |
| 5 | 137.204 | d5 | air |  |
| 6 | 64.415 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 7 | 50.453 | 1.5 | 1.83481 / 42.7 | element 5 |
| 8 | 14.374 | 4.9 | air |  |
| 9 | 70.866 | 1.3 | 1.83481 / 42.7 | element 6 |
| 10 | 34.761 | 2.69 | air |  |
| 11 | -117.315 | 1.3 | 1.835 / 42.7 | element 7 |
| 12 | 55.24 | 0.11 | air |  |
| 13 | 28.549 | 3.6 | 1.72856 / 28.7 | element 8 |
| 14 | -68.326 | 1.56 | air |  |
| 15 | -26.289 | 1.2 | 1.80399 / 46.6 | element 9 |
| 16 | 57.123 | 2.98 | 1.805 / 25.4 | element 10 |
| 17 | -59.459 | d17 | air |  |
| 18 | 72.249 | 3 | 1.497 / 81.6 | element 11 |
| 19 | -2125.705 | 0.2 | air |  |
| 20 | 30.408 | 8.3 | 1.58636 / 60.9 | element 12, asphere |
| 21 | -54.693 | 3.21 | air |  |
| 22 | -27.226 | 1.3 | 1.834 / 37.2 | element 13 |
| 23 | 163.995 | d23 | air |  |
| 24 | 47.752 | 7.13 | 1.497 / 81.6 | element 14 |
| 25 | -36.91 | 0.2 | air |  |
| 26 | 80.484 | 4.94 | 1.48749 / 70.2 | element 15 |
| 27 | -55.224 | 1.26 | 1.80518 / 25.4 | element 16 |
| 28 | -606.968 | 3.53 | air |  |
| 29 | -2231.16 | 0.2 | 1.52972 / 42.7 | element 17, asphere |
| 30 | -143.173 | 3.08 | 1.7725 / 49.6 | element 18 |
| 31 | -56.177 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.2012E-05 | -1.683E-08 | 2.9206E-11 |
| 20 | 0 | -4.646E-07 | 4.9779E-09 | 2.3052E-11 |
| 29 | 0 | -1.6478E-05 | -1.2918E-08 | -2.3672E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.12 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 29.61 | mm | 0.118 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.86 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.54 | mm | 0.262 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
