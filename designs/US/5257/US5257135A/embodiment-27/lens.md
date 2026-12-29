# Zoom lens, 10 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-27
- source: US5257135A
- example: Embodiment 27, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements and 9 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 1.5 | 11.28 | 7 | 5 | 37.675237 |
| 2 | 50 | 5.2 | not given | 6.027 | 5.427 | 3 | 2.5 | 52.025884 |
| 3 | 82.5 | 5.8 | not given | 15.774 | 1.5 | 1 | 0.5 | 57.951068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.316 | 1.2 | 1.84666 / 23.82 | element 1 |
| 2 | 42.904 | 6.5 | 1.67 / 57.07 | element 2 |
| 3 | 361.175 | 0.1 | air |  |
| 4 | 27.59 | 4 | 1.6968 / 56.47 | element 3 |
| 5 | 39.78 | d5 | air | asphere |
| 6 | 48.447 | 1.7 | 1.85 / 40.04 | element 4, asphere |
| 7 | 11.953 | 6 | air |  |
| 8 | 472.775 | 2.5 | 1.72 / 54.71 | element 5, asphere |
| 9 | 20.713 | 1.5 | air | asphere |
| 10 | 30.876 | 2.5 | 1.80518 / 25.43 | element 6, asphere |
| 11 | 454.37 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 18.031 | 6 | 1.51823 / 58.96 | element 7, asphere |
| 14 | -37.982 | 0.2 | air |  |
| 15 | -34.529 | 2 | 1.6815 / 36.64 | element 8 |
| 16 | -77.478 | d16 | air | asphere |
| 17 | 31.083 | 3 | 1.51823 / 58.96 | element 9, asphere |
| 18 | -32.429 | 1.5 | air |  |
| 19 | 49.174 | 2 | 1.84666 / 23.82 | element 10 |
| 20 | 17.626 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.6073E-08 | -9.6418E-11 | -1.4259E-13 |
| 6 | 0 | -1.382E-05 | 4.0342E-08 | 1.306E-09 |
| 8 | 0 | -2.6718E-05 | 4.0342E-08 | 1.306E-09 |
| 9 | 0 | -4.5869E-05 | 1.8981E-08 | 1.9735E-09 |
| 10 | 0 | -2.1466E-05 | 6.4402E-08 | -6.0869E-10 |
| 11 | 0 | -4.5505E-05 | 6.552E-08 | -1.4962E-09 |
| 13 | 0 | 3.3869E-06 | 7.0188E-08 | 2.3429E-09 |
| 16 | 0 | 3.0011E-05 | 1.8399E-07 | 2.5275E-09 |
| 17 | 0 | -3.4439E-05 | 5.1232E-08 | 5.637E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 27 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 27 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
