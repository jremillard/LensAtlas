# Zoom lens, 18 elements, 12.3 to 34.5 mm

- lens: US7248416B2/table-3
- source: US7248416B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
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

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 18 elements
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

| position | focal length | F-number | half field (deg) | d11 | d16 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | not given | not given | 28.88 | 3.12 | 12.39 | 37.894228 |
| 2 | 18 | not given | not given | 15.13 | 6.36 | 9.15 | 44.275905 |
| 3 | 34.5 | not given | not given | 2.74 | 13.31 | 2.2 | 63.250181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 472.11 | 2.55 | 1.805 / 39.1 | element 1 |
| 2 | -1687.632 | 0.2 | air |  |
| 3 | 71.142 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 18.101 | 6.76 | air |  |
| 5 | 40.578 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 19 | 9.72 | air | asphere |
| 7 | 380.093 | 1.8 | 1.7725 / 49.9 | element 4 |
| 8 | 21.914 | 0.2 | 1.52972 / 42.7 | element 5 |
| 9 | 21.914 | 0.5 | air | asphere |
| 10 | 21.732 | 4.33 | 1.601 / 37.9 | element 6 |
| 11 | 188.578 | d11 | air |  |
| 12 | 40.496 | 1.2 | 1.84666 / 23.8 | element 7 |
| 13 | 16.523 | 3.34 | 1.54256 / 46.7 | element 8 |
| 14 | -53.591 | 5.83 | air |  |
| 15 | 29.502 | 2.98 | 1.55205 / 46.3 | element 9 |
| 16 | -42.055 | d16 | air |  |
| 17 | -60.277 | 2.02 | 1.80518 / 25.4 | element 10 |
| 18 | -16.901 | 1.1 | 1.804 / 46.6 | element 11 |
| 19 | 69.174 | 0.85 | air |  |
| 20 | -37.477 | 1.1 | 1.75695 / 42.2 | element 12 |
| 21 | 19.81 | 2.06 | 1.80518 / 25.4 | element 13 |
| 22 | -174.266 | d22 | air |  |
| 23 | 34.447 | 4.64 | 1.497 / 81.6 | element 14 |
| 24 | -23.203 | 0.1 | air |  |
| 25 | 726.371 | 5.25 | 1.48749 / 70.2 | element 15 |
| 26 | -15.244 | 1.2 | 1.835 / 29.1 | element 16 |
| 27 | 69.568 | 0.74 | air |  |
| 28 | 190.169 | 0.1 | 1.52972 / 42.7 | element 17, asphere |
| 29 | 190.169 | 4.26 | 1.48749 / 70.2 | element 18 |
| 30 | -21.27 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -3.4238E-05 | -7.1547E-09 | -1.0324E-10 |
| 9 | 0 | -7.7559E-07 | -4.5921E-08 | 2.4198E-11 |
| 28 | 0 | -2.3297E-05 | 1.9028E-09 | 1.4837E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.27 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.27 | mm | 0.253 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
