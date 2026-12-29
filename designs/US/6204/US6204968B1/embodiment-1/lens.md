# Zoom lens, 6 elements, 38.9 to 112.7 mm, f/4.12 to 10.06

- lens: US6204968B1/embodiment-1
- source: US6204968B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.9 to 112.7
- f_number: 4.12 to 10.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having a camera shake
compensating function". It has 6 elements and 4 aspheric surfaces. The focal length is 38.9 to 112.7
mm at f/4.12 to 10.06. The table gives 2 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.12 | not given | 1.974 | 14.277 | 8.418566 |
| 2 | 112.7 | 10.06 | not given | 19.858 | 1.776 | 59.778444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.134 | 1.48 | 1.805 / 40.97 | element 1 |
| 2 | -43.384 | 0.691 | air |  |
| 3 | 84.476 | 3.947 | 1.48749 / 70.44 | element 2 |
| 4 | -28.73 | d4 | air |  |
| 5 | 37.755 | 2.862 | 1.84506 / 23.66 | element 3, asphere |
| 6 | 29.619 | 1.974 | air | asphere |
| 7 | -37.076 | 3.257 | 1.5168 / 64.2 | element 4 |
| 8 | -11.74 | 2.566 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -93.451 | 3.454 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -29.294 | 3.651 | air | asphere |
| 12 | -12.159 | 0.987 | 1.7885 / 45.68 | element 6 |
| 13 | -98.834 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -1.7862E-04 | 0 | -1.6659E-06 | 0 | -3.8927E-09 | 0 |
| 6 | 0 | 0 | -1.3469E-04 | 0 | -1.4553E-06 | 0 | 1.3468E-08 | 0 |
| 10 | 0 | -3.7915E-04 | 2.0239E-04 | -4.0425E-05 | 4.4402E-06 | 7.713E-08 | -4.6861E-08 | -4.3276E-10 |
| 11 | 0 | -3.1594E-04 | 7.2536E-05 | -1.1831E-05 | -1.8478E-08 | 5.4421E-08 | 4.4369E-08 | -9.114E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|
| 5 | 4.49E-11 | 0 | -1.6019E-12 | 0 | 0 | 0 |
| 6 | -1.1665E-10 | 0 | -1.0306E-12 | 0 | 6.7707E-16 | 6.0892E-17 |
| 10 | 3.3181E-10 | 8.0295E-12 | -2.2144E-12 | -3.9322E-15 | -3.7118E-18 | 0 |
| 11 | 1.2688E-10 | 5.0618E-11 | -1.7558E-13 | -2.3579E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 112.7 | mm | 0.451 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
