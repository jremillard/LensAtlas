# Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.9 to 8.1

- lens: US5166828A/embodiment-1
- source: US5166828A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 3.9 to 8.1
- half_field_deg: 28.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 39.33 to 101.33 mm at f/3.9 to 8.1, with a half field of
28.8 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.9 | 28.8 | 4.933 | 14.358 | 7.249501 |
| 2 | 63.13 | 5.5 | 18.9 | 11.853 | 7.437 | 24.382577 |
| 3 | 101.33 | 8.1 | 12.05 | 16.913 | 2.377 | 51.015753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.137 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 18.493 | 0.3 | air |  |
| 3 | 16.628 | 3.13 | 1.48749 / 70.2 | element 2 |
| 4 | 76.831 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -12.54 | 1.2 | 1.7725 / 49.66 | element 3 |
| 7 | 60.207 | 3.42 | 1.76182 / 26.55 | element 4 |
| 8 | -14.176 | 0.15 | air |  |
| 9 | 82.068 | 2.2 | 1.51823 / 58.96 | element 5 |
| 10 | -17.833 | 0.8 | air | asphere |
| 11 | -11.951 | 1.2 | 1.80518 / 25.43 | element 6 |
| 12 | 91.76 | 3.75 | 1.6968 / 55.52 | element 7 |
| 13 | -12.508 | d13 | air |  |
| 14 | -31.577 | 2.74 | 1.84666 / 23.78 | element 8 |
| 15 | -19.29 | 0.98 | air |  |
| 16 | -21.191 | 1.54 | 1.7725 / 49.66 | element 9 |
| 17 | -211.645 | 3.15 | air |  |
| 18 | -24.322 | 1.85 | 1.6968 / 55.52 | element 10 |
| 19 | -112.441 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.3413E-05 | 1.4744E-07 | 4.3055E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.25 | mm | 0.029 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.38 | mm | 0.0975 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.02 | mm | 0.204 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
