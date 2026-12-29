# Zoom lens, 6 elements, 9 to 45 mm, f/2.8

- lens: US4995707A/embodiment-10
- source: US4995707A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 45
- f_number: 2.8
- half_field_deg: 25 to 5.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 9 to 45 mm at f/2.8, with a half field of 25 to 5.35
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 3.243 | 6.089 | 32.358 | 23.508918 |
| 2 | 20 | 2.8 | not given | 23.018 | 6.968 | 11.704 | 23.509139 |
| 3 | 45 | 2.8 | 5.35 | 35.638 | 3.45 | 2.601 | 23.50905 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.1613 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 23.6799 | 2.221 | air |  |
| 3 | 25.5077 | 9.2 | 1.60729 / 49.19 | element 2 |
| 4 | -181.6475 | d4 | air |  |
| 5 | -23.269 | 0.9996 | 1.883 / 40.78 | element 3 |
| 6 | 14.686 | d6 | air | asphere |
| 7 | -33.0589 | 2.5031 | 1.84666 / 23.78 | element 4, asphere |
| 8 | -16.2936 | d8 | air |  |
| 9 | infinity | 11.8234 | air | stop |
| 10 | 40.4965 | 0.9998 | 1.84666 / 23.78 | element 5 |
| 11 | 15.7317 | 0.5685 | air |  |
| 12 | 11.282 | 7.5639 | 1.60311 / 60.7 | element 6 |
| 13 | -19.6041 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.3336E-04 | 9.1871E-07 | -1.2263E-08 |
| 7 | 0 | -2.463E-05 | 6.2366E-07 | -6.2821E-09 |
| 13 | 0 | 1.3312E-04 | 4.018E-07 | 1.9204E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.5 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.5 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.5 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
