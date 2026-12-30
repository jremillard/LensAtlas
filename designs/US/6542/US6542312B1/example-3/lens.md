# Zoom lens, 10 elements, 3.741 to 67.711 mm, f/1.853 to 3.53

- lens: US6542312B1/example-3
- source: US6542312B1
- example: Example 3, tables 19 to 21, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.741 to 67.711
- f_number: 1.853 to 3.53
- half_field_deg: 29.978 to 1.671
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
using the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.741 to 67.711 mm
at f/1.853 to 3.53, with a half field of 29.978 to 1.671 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.741 | 1.853 | 29.978 | 0.6 | 18.62 | 9.11 | 1 | 1.779822 |
| 2 | 27.013 | 2.359 | 4.202 | 13.989 | 5.231 | 2.372 | 7.738 | 1.779672 |
| 3 | 67.711 | 3.53 | 1.671 | 17.136 | 2.084 | 9.11 | 1 | 1.780181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.919 | 0.7 | 1.80518 / 25.5 | element 1 |
| 2 | 19.615 | 4.4 | 1.60311 / 60.7 | element 2 |
| 3 | -92.408 | 0.15 | air |  |
| 4 | 17.095 | 2.6 | 1.6968 / 55.6 | element 3 |
| 5 | 47.364 | d5 | air |  |
| 6 | 47.364 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 4.347 | 1.99 | air |  |
| 8 | -6.281 | 0.6 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 5.246 | 1.6 | 1.80518 / 25.5 | element 6 |
| 10 | -71.95 | d10 | air |  |
| 11 | 6.341 | 3.9 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -12.81 | 0.1 | air | asphere |
| 13 | 12.499 | 1.5 | 1.60602 / 57.4 | element 8 |
| 14 | -350 | 0.5 | 1.80518 / 25.5 | element 9 |
| 15 | 5.155 | d15 | air |  |
| 16 | 7.723 | 2.16 | 1.5145 / 63.1 | element 10, asphere |
| 17 | -51.103 | d17 | air |  |
| 18 | infinity | 3.2 | 1.51633 / 64.1 | filters and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -4.21638 | -2.03538E-03 | 8.45995E-06 |
| 11 | -0.891691 | -1.07243E-04 | -7.16355E-07 |
| 12 | -8.21468 | -1.37381E-05 | -1.74784E-07 |
| 16 | 0.494005 | -2.0552E-04 | -1.05605E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.741 | mm | 0.015 | printed | Example 3, tables 19 to 21, in text.md |
| f_2 | focal length | position 2 | 27.013 | mm | 0.108 | printed | Example 3, tables 19 to 21, in text.md |
| f_3 | focal length | position 3 | 67.711 | mm | 0.271 | printed | Example 3, tables 19 to 21, in text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 15 | 12.177 | mm | 0.02 | printed | below the tables of example 3 in text.md |
| f_group4 | focal length of group 4 | surfaces 16 to 17 | 13.204 | mm | 0.02 | printed | below the tables of example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says the spaces are for an object 2 m away. For this example the image stays at the same
  place at all three positions only for a far object (to 0.0005), so a far object is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
