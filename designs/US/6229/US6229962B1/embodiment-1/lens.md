# Zoom lens, 13 elements, 5.2 mm, f/2.3

- lens: US6229962B1/embodiment-1
- source: US6229962B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.3
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 13 elements and 2 aspheric surfaces. The focal length is 5.2 mm at f/2.3, with a half field of
39 degrees.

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
- Half field: 39.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.621 | 2.85 | 1.80518 / 25.42 | element 1 |
| 2 | 47.876 | 7.5 | 1.60311 / 60.64 | element 2 |
| 3 | -207.117 | 0.1 | air |  |
| 4 | 45.137 | 3.2 | 1.79952 / 42.22 | element 3 |
| 5 | 130.28 | 1 | air |  |
| 6 | 58.028 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 10.05 | 7.5 | air |  |
| 8 | -16.815 | 1.01 | 1.8044 / 39.59 | element 5 |
| 9 | 16 | 0.3 | air |  |
| 10 | 18.462 | 4.5 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -31.513 | 28.87 | air |  |
| 12 | infinity | 5.32 | air | stop |
| 13 | -17.158 | 1 | 1.7725 / 49.6 | element 7 |
| 14 | -33.394 | 12.38 | air |  |
| 15 | 22.156 | 4 | 1.56384 / 60.67 | element 8 |
| 16 | -70 | 0.1 | air | asphere |
| 17 | 80 | 4 | 1.834 / 37.16 | element 9 |
| 18 | -163.569 | 0.1 | air |  |
| 19 | 28.813 | 1.5 | 1.80518 / 25.42 | element 10 |
| 20 | 20.109 | 4.1 | air |  |
| 21 | 45.68 | 2 | 1.80518 / 25.42 | element 11 |
| 22 | 16.12 | 6.22 | 1.48749 / 70.23 | element 12 |
| 23 | -23.619 | 5.36 | air |  |
| 24 | 30.405 | 8 | 1.60311 / 60.64 | element 13 |
| 25 | 38.267 | 12.121852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 4.21874E-05 | -2.70477E-07 | 5.14683E-09 | 5.67171E-11 |
| 16 | 0 | 4.23278E-05 | 7.81284E-08 | -1.07671E-09 | 5.08632E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
