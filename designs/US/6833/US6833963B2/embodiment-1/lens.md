# Zoom lens, 10 elements, 39.01 to 220 mm, f/5.8 to 13.8

- lens: US6833963B2/embodiment-1
- source: US6833963B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.01 to 220
- f_number: 5.8 to 13.8
- half_field_deg: 28.1 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 39.01 to 220 mm at f/5.8 to 13.8, with a half field of 28.1
to 5.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39.01 | 5.8 | 28.1 | 2.5 | 4.68 | 13.55 | 9.272885 |
| 2 | 90 | 8 | 13 | 12.95 | 1.3 | 7.38 | 34.308127 |
| 3 | 220 | 13.8 | 5.6 | 17.46 | 0.68 | 2.87 | 104.389908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.04 | 1 | 1.69984 / 33.4 | element 1 |
| 2 | 100 | 2.66 | 1.84474 / 40.5 | element 2 |
| 3 | -46.194 | 0.1 | air |  |
| 4 | 64.115 | 3 | 1.497 / 81.6 | element 3 |
| 5 | -45.87 | d5 | air |  |
| 6 | -29.652 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 14.552 | 4.77 | 1.86 / 25.3 | element 5 |
| 8 | 91.33 | d8 | air |  |
| 9 | 13.572 | 1.4 | 1.84666 / 23.8 | element 6 |
| 10 | 9.302 | 6.43 | 1.58636 / 60.9 | element 7 |
| 11 | -29.451 | d11 | air | asphere |
| 12 | -123.419 | 2.8 | 1.58547 / 29.9 | element 8, asphere |
| 13 | -30.219 | 4.14 | air |  |
| 14 | -9.972 | 1 | 1.73511 / 53.7 | element 9 |
| 15 | 200 | 2.01 | 1.84666 / 23.8 | element 10 |
| 16 | -363.92 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 6.7526E-05 | 2.6389E-09 | 0 |
| 12 | 0 | 7.8475E-05 | 1.8697E-07 | 3.2046E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.29 | mm | 0.137 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 220 | mm | 0.88 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 104.1 | mm | 0.416 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
