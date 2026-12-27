# Zoom lens, 19 elements, 12.3 to 34.5 mm

- lens: US7508594B2/embodiment-2
- source: US7508594B2
- example: Embodiment 2, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 19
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

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 19 elements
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

| position | focal length | F-number | half field (deg) | d10 | d15 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | not given | not given | 26.39 | 3.03 | 14.17 | 37.901071 |
| 2 | 18.01 | not given | not given | 13.76 | 6.86 | 10.34 | 43.58194 |
| 3 | 34.5 | not given | not given | 2.5 | 15.01 | 2.2 | 61.253397 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 598.572 | 2.88 | 1.53172 / 48.9 | element 1 |
| 2 | -598.572 | 0.2 | air |  |
| 3 | 80.29 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 18.158 | 5.78 | air |  |
| 5 | 30.961 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 17.5 | 11.18 | air | asphere |
| 7 | 208.181 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 8 | 102.44 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 24.291 | 5.6 | 1.71736 / 29.5 | element 6 |
| 10 | 90.685 | d10 | air |  |
| 11 | 60.821 | 1.2 | 1.84666 / 23.8 | element 7 |
| 12 | 17.218 | 3.52 | 1.54072 / 47.2 | element 8 |
| 13 | -59.294 | 1.25 | air |  |
| 14 | 24.832 | 3.01 | 1.59551 / 39.2 | element 9 |
| 15 | -49.682 | d15 | air |  |
| 16 | -81.614 | 2.02 | 1.80518 / 25.4 | element 10 |
| 17 | -19.812 | 1.1 | 1.804 / 46.6 | element 11 |
| 18 | 86.641 | 0.8 | air |  |
| 19 | -37.35 | 1.1 | 1.7859 / 44.2 | element 12 |
| 20 | 13.396 | 3.09 | 1.8061 / 33.3 | element 13 |
| 21 | -237.163 | d21 | air |  |
| 22 | 35.712 | 5.63 | 1.497 / 81.6 | element 14 |
| 23 | -16.243 | 1.2 | 1.834 / 37.2 | element 15 |
| 24 | -21.456 | 0.1 | air |  |
| 25 | 227.248 | 4.86 | 1.497 / 81.6 | element 16 |
| 26 | -19.929 | 1 | 1.8061 / 33.3 | element 17 |
| 27 | 103.85 | 0.98 | air |  |
| 28 | -620.276 | 0.1 | 1.52972 / 42.7 | element 18, asphere |
| 29 | -620.276 | 3.56 | 1.48749 / 70.2 | element 19 |
| 30 | -26.123 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -3.5544E-05 | -2.7224E-08 | -1.9752E-11 |
| 7 | 0 | 6.4089E-06 | 3.4632E-08 | 1.7295E-10 |
| 28 | 0 | -2.4048E-05 | -2.3473E-08 | 1.7971E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 18.01 | mm | 0.072 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.57 | mm | 0.174 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.25 | mm | 0.245 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
