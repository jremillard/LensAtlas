# Zoom lens, 6 elements, 5.8 to 17.4 mm, f/2.7 to 5.3

- lens: US6917476B2/embodiment-7
- source: US6917476B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.4
- f_number: 2.7 to 5.3
- half_field_deg: 33.1 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 5.8 to 17.4 mm at f/2.7 to 5.3, with a half field of 33.1 to
11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.7 | 33.1 | 15.13 | 3.29 | 2.46 | -0.002176 |
| 2 | 9.6 | 3.5 | 20.7 | 7.21 | 7 | 2.31 | -0.000497 |
| 3 | 17.4 | 5.3 | 11.8 | 1.78 | 14.23 | 2.01 | 0.009711 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 382.81 | 0.7 | 1.83481 / 42.7 | element 1 |
| 2 | 7.176 | 1.7 | air |  |
| 3 | 15.602 | 1.8 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 107.333 | d4 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 6.23 | 1.8 | 1.58913 / 61.2 | element 3, asphere |
| 7 | -16.478 | 0.2 | air | asphere |
| 8 | 9.421 | 1.8 | 1.8061 / 40.9 | element 4 |
| 9 | -610.289 | 1.8 | 1.80518 / 25.4 | element 5 |
| 10 | 3.559 | d10 | air |  |
| 11 | 21.153 | 1.9 | 1.6935 / 53.2 | element 6 |
| 12 | -14.8 | d12 | air |  |
| 13 | infinity | 2 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.8796E-04 | 6.1541E-06 | 1.3E-07 |
| 4 | 0 | -5.1128E-04 | 1.0043E-05 | -6.5399E-08 |
| 6 | 0 | -5.5647E-04 | -7.6617E-06 | 1.6838E-07 |
| 7 | 0 | 3.3457E-04 | -1.6056E-05 | 1.2308E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.5 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.5 mm shorter than printed.
