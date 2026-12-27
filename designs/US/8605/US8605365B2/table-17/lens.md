# Zoom lens, 8 elements, 2.64 to 7.85 mm, f/1.34 to 2.48

- lens: US8605365B2/table-17
- source: US8605365B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.64 to 7.85
- f_number: 1.34 to 2.48
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 2.64 to 7.85 mm at f/1.34 to 2.48. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 2.64 | 1.34 | not given | 12.706 | 9.075 | 5.103922 |
| 2 | 7.85 | 2.48 | not given | 2.47 | 0.984 | 13.195583 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.834 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 9.471 | 3.08 | air |  |
| 3 | 16.9 | 0.9 | 1.6968 / 55.5 | element 2 |
| 4 | 6.738 | 5.21 | air |  |
| 5 | -16 | 0.8 | 1.497 / 81.6 | element 3 |
| 6 | 10.33 | 2.7 | 1.80518 / 25.4 | element 4 |
| 7 | 62.65 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.6 | 2.05 | 1.48749 / 70.2 | element 5 |
| 10 | 14.63 | 0.1 | air |  |
| 11 | 8.78 | 4.77 | 1.58913 / 61.2 | element 6, asphere |
| 12 | -29.643 | 0.15 | air | asphere |
| 13 | 22.253 | 0.8 | 1.80518 / 25.4 | element 7 |
| 14 | 5.31 | 5.3 | 1.51742 / 52.4 | element 8 |
| 15 | -21.5 | 1 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.5E-04 | 4.04E-06 | -2.47E-07 | 3.6E-09 |
| 12 | 0 | 2.46E-04 | 6.02E-06 | -4.2E-07 | 8.32E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.64 | mm | 0.0106 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 7.85 | mm | 0.0314 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.2 | mm | 0.0528 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
