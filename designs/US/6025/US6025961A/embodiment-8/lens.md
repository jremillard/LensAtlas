# Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.69 to 5.77

- lens: US6025961A/embodiment-8
- source: US6025961A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.69 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 5
elements and 3 aspheric surfaces. The focal length is 7.2 to 20.9 mm at f/3.69 to 5.77. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.69 | not given | 21.234 | 3 | 9.194166 |
| 2 | 12.3 | 4.46 | not given | 10.062 | 8.55 | 9.195068 |
| 3 | 20.9 | 5.77 | not given | 3.5 | 17.998 | 9.184446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.842 | 1.619 | 1.76743 / 49.48 | element 1, asphere |
| 2 | 5.996 | 2.906 | air |  |
| 3 | 8.207 | 2.277 | 1.80518 / 25.46 | element 2 |
| 4 | 11.029 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 9.493 | 3.265 | 1.51178 / 69.07 | element 3, asphere |
| 7 | -16.257 | 2.138 | air | asphere |
| 8 | 59.479 | 2.122 | 1.84666 / 23.83 | element 4 |
| 9 | 11.539 | 1.246 | air |  |
| 10 | -474.575 | 2.345 | 1.54072 / 47.2 | element 5 |
| 11 | -11.957 | d11 | air |  |
| 12 | infinity | 4 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.6239E-04 | -1.8686E-06 | 6.5406E-08 | -3.9915E-10 | -3.3141E-12 |
| 6 | 0 | -1.8532E-04 | 6.7274E-06 | 1.259E-08 | -3.4303E-10 | -6.631E-14 |
| 7 | 0 | 2.1513E-04 | 7.6806E-06 | 7.638E-08 | 1.7846E-10 | 3.0791E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
