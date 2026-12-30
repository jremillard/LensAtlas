# Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.43 to 5.77

- lens: US6025961A/embodiment-6
- source: US6025961A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.43 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 5
elements and 3 aspheric surfaces. The focal length is 7.2 to 20.9 mm at f/3.43 to 5.77. The table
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
| 1 | 7.2 | 3.43 | not given | 17.682 | 3 | 4.854936 |
| 2 | 12.3 | 4.29 | not given | 8.748 | 7.597 | 4.857802 |
| 3 | 20.9 | 5.77 | not given | 3.5 | 15.42 | 4.849219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.213 | 1.562 | 1.805 / 40.97 | element 1, asphere |
| 2 | 5.697 | 2.25 | air |  |
| 3 | 7.603 | 2.623 | 1.80518 / 25.46 | element 2 |
| 4 | 10.754 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 4.881 | 4.287 | 1.48749 / 70.44 | element 3 |
| 7 | -44.215 | 0.51 | air |  |
| 8 | -30.927 | 2.124 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 58.669 | 1.158 | air | asphere |
| 10 | 42.029 | 2.254 | 1.51823 / 58.96 | element 5 |
| 11 | 48.047 | d11 | air |  |
| 12 | infinity | 4 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.1342E-04 | 9.5012E-07 | 3.0259E-08 | -7.7644E-10 | 7.5944E-12 |
| 8 | 0 | -1.152E-03 | -2.779E-05 | -3.8221E-07 | -7.5295E-10 | -5.2428E-13 |
| 9 | 0 | 2.9172E-04 | 3.9502E-05 | 3.0055E-07 | 5.1411E-10 | 9.8641E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
