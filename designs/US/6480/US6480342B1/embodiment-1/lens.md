# Zoom lens, 8 elements, 39.3 to 111 mm, f/4.76 to 10.9

- lens: US6480342B1/embodiment-1
- source: US6480342B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 111
- f_number: 4.76 to 10.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39.3 to 111 mm at f/4.76 to 10.9. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d15 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.76 | not given | 13.16 | 9.208833 |
| 2 | 70.03 | 7.6 | not given | 5.7 | 36.059711 |
| 3 | 111 | 10.9 | not given | 2.18 | 71.820514 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 700 | 1.26 | 1.7 / 48.08 | element 1 |
| 2 | 53.401 | 0.5 | air |  |
| 3 | 27.738 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 25.693 | 3.2 | air |  |
| 5 | 54.469 | 2.1 | 1.62004 / 36.26 | element 3 |
| 6 | 14.395 | 7.41 | 1.56384 / 60.7 | element 4 |
| 7 | -14.395 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -163.797 | 0.24 | 1.5254 / 51.81 | element 5, asphere |
| 10 | -497.273 | 1.49 | 1.60738 / 56.81 | element 6 |
| 11 | 28.374 | 0.25 | air |  |
| 12 | 26.214 | 3.73 | 1.54814 / 45.79 | element 7 |
| 13 | -54.731 | 4.63 | air |  |
| 14 | -10.854 | 1.53 | 1.6968 / 55.53 | element 8 |
| 15 | -46.324 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.016 | -1.09991E-04 | -8.68354E-07 | 6.2532E-09 | -2.59077E-10 | 0.00000000000264658 |
| 9 | 309.034 | 6.5767E-05 | 1.96727E-07 | 1.15175E-08 | -1.69765E-10 | 1.10705E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70.03 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 111 | mm | 0.444 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.21 | mm | 0.0368 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.08 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.9 | mm | 0.288 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The heading prints 70.030 for the middle focal length and the table of the spaces 70.300. The
  first one fits the lens and is used.
- The exponent of A12 of surface 3 is printed as 100^-12. It is taken as 10^-12.
