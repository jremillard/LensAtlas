# Zoom lens, 19 elements, 16.48 to 43.7 mm

- lens: US7301711B2/table-3
- source: US7301711B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 43.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fast zoom lens system". It has 19 elements and 3
aspheric surfaces. The focal length is 16.48 to 43.7 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | not given | not given | 2.6 | 20.01 | 5.48 | 39.116166 |
| 2 | 28 | not given | not given | 17.01 | 9.55 | 3.19 | 51.143422 |
| 3 | 43.7 | not given | not given | 31.39 | 4.1 | 2 | 62.752791 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.163 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 80.809 | 5.95 | 1.713 / 53.9 | element 2 |
| 3 | 303.814 | 0.2 | air |  |
| 4 | 61.686 | 4.44 | 1.7725 / 49.6 | element 3 |
| 5 | 108.51 | d5 | air |  |
| 6 | 53.312 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 7 | 43.123 | 1.5 | 1.83481 / 42.7 | element 5 |
| 8 | 13.72 | 5.3 | air |  |
| 9 | 77.012 | 1.3 | 1.83481 / 42.7 | element 6 |
| 10 | 35.138 | 2.46 | air |  |
| 11 | -117.435 | 1.3 | 1.83481 / 42.7 | element 7 |
| 12 | 52.81 | 0.31 | air |  |
| 13 | 29.421 | 3.38 | 1.7552 / 27.5 | element 8 |
| 14 | -79.722 | 1.47 | air |  |
| 15 | -25.013 | 1.2 | 1.804 / 46.6 | element 9 |
| 16 | 50.159 | 2.81 | 1.80518 / 25.4 | element 10 |
| 17 | -57.066 | d17 | air |  |
| 18 | 58.296 | 3.68 | 1.497 / 81.6 | element 11 |
| 19 | -215.716 | 0.2 | air |  |
| 20 | 29.453 | 0.1 | 1.52972 / 42.7 | element 12, asphere |
| 21 | 29.239 | 7.72 | 1.48749 / 70.2 | element 13 |
| 22 | -46.01 | 2.1 | air |  |
| 23 | -28.147 | 1.4 | 1.834 / 37.2 | element 14 |
| 24 | 155.954 | d24 | air |  |
| 25 | 48.595 | 7.02 | 1.497 / 81.6 | element 15 |
| 26 | -39.282 | 0.49 | air |  |
| 27 | 72.399 | 4.83 | 1.48749 / 70.2 | element 16 |
| 28 | -55.265 | 1.2 | 1.80518 / 25.4 | element 17 |
| 29 | -371.641 | 3.86 | air |  |
| 30 | -4232.536 | 0.2 | 1.52972 / 42.7 | element 18, asphere |
| 31 | -145.374 | 2.98 | 1.7725 / 49.6 | element 19 |
| 32 | -56.372 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.2887E-05 | -2.2251E-08 | 5.1021E-11 |
| 20 | 0 | -4.4374E-07 | 1.6548E-08 | -1.187E-11 |
| 30 | 0 | -1.7062E-05 | -1.0719E-08 | -2.4695E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.12 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.15 | mm | 0.205 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.76 | mm | 0.251 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
