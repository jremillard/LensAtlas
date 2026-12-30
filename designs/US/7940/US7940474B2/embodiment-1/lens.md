# Zoom lens, 7 elements, 5.09 to 19.21 mm, f/2.84 to 6.04

- lens: US7940474B2/embodiment-1
- source: US7940474B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 19.21
- f_number: 2.84 to 6.04
- half_field_deg: 38.8 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 4 aspheric surfaces. The focal length is 5.09 to 19.21 mm at f/2.84 to 6.04, with a half field
of 38.8 to 11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 2.84 | 38.8 | 14.24 | 4.67 | 3.14 | 0.415645 |
| 2 | 10 | 4 | 21.5 | 5.69 | 10.73 | 2.4 | 0.398798 |
| 3 | 19.21 | 6.04 | 11.45 | 1 | 20.21 | 2.8 | 0.335803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.351 | 1.1 | 1.858 / 40.1 | element 1, asphere |
| 2 | 4.227 | 2.06 | air | asphere |
| 3 | 8.491 | 1.65 | 1.92286 / 20.9 | element 2 |
| 4 | 17.696 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.464 | 1.39 | 1.766 / 46.8 | element 3, asphere |
| 7 | 48.725 | 0.34 | air |  |
| 8 | 6.197 | 1.18 | 1.51742 / 52.2 | element 4 |
| 9 | 31.379 | 0.45 | 1.92286 / 20.9 | element 5 |
| 10 | 4.018 | 0.51 | air |  |
| 11 | 38.236 | 1.13 | 1.80518 / 25.5 | element 6 |
| 12 | -15.812 | d12 | air |  |
| 13 | 28.62 | 1.54 | 1.5147 / 63.8 | element 7 |
| 14 | -21.925 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.51678 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.51678 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.65409E-04 | 2.19545E-05 | -3.66287E-07 | 2.36025E-09 |
| 2 | -0.463912 | -1.06486E-03 | -1.36362E-05 | 1.46498E-06 | -5.67865E-08 |
| 6 | -1 | 3.48355E-04 | 0 | 0 | 0 |
| 14 | -0.353781 | 7.32041E-05 | 1.44298E-05 | -1.14533E-06 | 2.56088E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 19.21 | mm | 0.0768 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
