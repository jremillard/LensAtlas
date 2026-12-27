# Zoom lens, 17 elements, 12.3 to 34.5 mm

- lens: US7248416B2/table-7
- source: US7248416B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 17 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.5 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | not given | not given | 34.72 | 2.75 | 6.09 | 37.889503 |
| 2 | 20 | not given | not given | 15.57 | 5.97 | 5.2 | 46.915602 |
| 3 | 34.5 | not given | not given | 3.94 | 11.25 | 2.2 | 63.598854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.127 | 2.1 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 29.886 | 4.14 | air |  |
| 3 | 50.059 | 1.7 | 1.73126 / 53 | element 2 |
| 4 | 21.41 | 12.11 | air |  |
| 5 | -135.838 | 1.95 | 1.74534 / 53 | element 3 |
| 6 | 27.089 | 2.49 | air | asphere |
| 7 | 29.994 | 3.64 | 1.82555 / 24.6 | element 4 |
| 8 | 120.872 | d8 | air |  |
| 9 | 29.694 | 1 | 1.80518 / 25.4 | element 5 |
| 10 | 16.604 | 3.96 | 1.52367 / 49.8 | element 6 |
| 11 | -141.762 | 0.1 | air |  |
| 12 | 27.47 | 4.9 | 1.497 / 81.6 | element 7 |
| 13 | -18.337 | 1 | 1.8004 / 42.2 | element 8 |
| 14 | -29.306 | d14 | air |  |
| 15 | -44.364 | 2.53 | 1.84666 / 23.8 | element 9 |
| 16 | -13.71 | 1 | 1.81674 / 38 | element 10 |
| 17 | 438.367 | 0.93 | air |  |
| 18 | -34.805 | 1 | 1.804 / 46.6 | element 11 |
| 19 | 23.818 | 2.2 | 1.80518 / 25.4 | element 12 |
| 20 | -194.537 | d20 | air |  |
| 21 | 97.963 | 4.33 | 1.497 / 81.6 | element 13 |
| 22 | -17.216 | 0.1 | air |  |
| 23 | -53.058 | 5.03 | 1.48749 / 70.2 | element 14 |
| 24 | -12.949 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -41.506 | 0.1 | air |  |
| 26 | -292.968 | 0.1 | 1.52972 / 42.7 | element 16, asphere |
| 27 | -39.18 | 1.12 | 1.48749 / 70.2 | element 17 |
| 28 | -46.99 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.6314E-05 | -2.3372E-08 | 2.8111E-11 | -1.2557E-14 |
| 6 | 0 | 1.5008E-05 | -3.956E-08 | -4.4122E-11 | 4.2243E-13 |
| 26 | 0 | -1.2831E-05 | -1.8041E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.92 | mm | 0.188 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.61 | mm | 0.254 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
