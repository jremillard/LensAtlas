# Zoom lens, 10 elements, 6.9 to 38.799 mm, f/1.44 to 2.17

- lens: US5189558A/embodiment-7
- source: US5189558A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 38.799
- f_number: 1.44 to 2.17
- half_field_deg: 24.5 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and 2 aspheric surfaces. The focal length is 6.9 to 38.799 mm at f/1.44
to 2.17, with a half field of 24.5 to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by P = 1 + K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 1.44 | 24.5 | 0.6 | 8.329 | 4.044 | 3.464 | 0.1243633 |
| 2 | 16.362 | not given | not given | 9.34 | 3.958 | 2.5 | 5.008 | 0.1253802 |
| 3 | 38.799 | 2.17 | 4.6 | 15.258 | 1 | 5.508 | 2 | 0.123626 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.6905 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 20.4286 | 4.4 | 1.60311 / 60.7 | element 2 |
| 3 | -283.3472 | 0.15 | air |  |
| 4 | 20.9192 | 3.1 | 1.60311 / 60.7 | element 3 |
| 5 | 70.172 | d5 | air |  |
| 6 | 107.127 | 0.8 | 1.8061 / 40.95 | element 4 |
| 7 | 5.7148 | 2.2 | air |  |
| 8 | -8.3221 | 0.7 | 1.60738 / 56.81 | element 5 |
| 9 | 7.8205 | 2.1 | 1.84666 / 23.78 | element 6 |
| 10 | -126.6923 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 9.2402 | 3.8 | 1.58913 / 60.97 | element 7, asphere |
| 13 | -62.7605 | 0.15 | air |  |
| 14 | 9.0124 | 4.1 | 1.58913 / 60.97 | element 8 |
| 15 | -69.0295 | 0.15 | air |  |
| 16 | 26.1836 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 5.1686 | d17 | air |  |
| 18 | 6.7364 | 4 | 1.48749 / 70.2 | element 10, asphere |
| 19 | -21.1553 | d19 | air |  |
| 20 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.5905E-04 | -2.3436E-06 | 6.2261E-09 |
| 18 | 0 | -3.954E-04 | -6.9335E-06 | -1.1826E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.0276 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 16.362 | mm | 0.0654 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 38.799 | mm | 0.155 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of the space behind surface 10 is printed 0.329. With it the focal length is not
  6.9; with 8.329 it is, and the image keeps its place at all three settings. The digit 8 was lost.
- The table prints the last glass plate with a shifted line; it lies between surfaces 20 and 21.
- The table was read by an AI from the text of the patent and traced before it was taken.
