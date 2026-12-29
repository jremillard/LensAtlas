# Zoom lens, 6 elements, 10 to 25 mm, f/1.8

- lens: US4810071A/embodiment-1
- source: US4810071A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 1.8
- half_field_deg: 23 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Variable focal length lens system". It has
6 elements and one aspheric surface. The focal length is 10 to 25 mm at f/1.8, with a half field of
23 to 8.5 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d12 |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 23 | 1.7 | 22.507 | 7.128911 |
| 2 | 25 | 1.8 | 8.5 | 23.81 | 0.4 | 7.120057 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.2711 | 1.4 | 1.80518 / 25.43 | element 1 |
| 2 | 19.4182 | 4.6 | 1.60311 / 60.7 | element 2 |
| 3 | 381.9549 | d3 | air |  |
| 4 | -66.6923 | 1.4 | 1.6516 / 58.52 | element 3 |
| 5 | 19.8213 | d5 | air |  |
| 6 | 5.9984 | 2.9 | 1.7725 / 49.66 | element 4 |
| 7 | 25.3722 | 1 | air |  |
| 8 | infinity | 1.9702 | air | stop |
| 9 | -10.7502 | 1 | 1.80518 / 25.43 | element 5, asphere |
| 10 | 7.1338 | 0.3131 | air |  |
| 11 | 8.0711 | 1.8 | 1.7725 / 49.66 | element 6 |
| 12 | -11.7568 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.7215E-03 | -1.606E-05 | 3.8639E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
