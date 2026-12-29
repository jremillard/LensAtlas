# Zoom lens, 6 elements, 8.7 to 24.37 mm, f/2.89 to 4.49

- lens: US6611386B2/embodiment-2
- source: US6611386B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.7 to 24.37
- f_number: 2.89 to 4.49
- half_field_deg: 30.7 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 5 aspheric surfaces. The focal length is 8.7 to 24.37 mm at f/2.89 to 4.49, with a half
field of 30.7 to 11.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 8.7 | 2.89 | 30.7 | 22.96 | 2 | 1.479252 |
| 2 | 24.37 | 4.49 | 11.3 | 2.37 | 13.91 | 1.469804 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 8.631 | 2.31 | air |  |
| 3 | 8.853 | 2.41 | 1.80517 / 25.4 | element 2, asphere |
| 4 | 13.838 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 12.412 | 2.66 | 1.497 / 81.6 | element 3, asphere |
| 7 | -26.433 | 0.15 | air |  |
| 8 | 8.921 | 2.55 | 1.497 / 81.6 | element 4, asphere |
| 9 | 178.828 | 3.03 | air |  |
| 10 | 17.192 | 0.7 | 1.84665 / 23.8 | element 5 |
| 11 | 5.308 | 5.89 | air |  |
| 12 | 12.835 | 2.06 | 1.68893 / 31.1 | element 6, asphere |
| 13 | 42.641 | d13 | air |  |
| 14 | infinity | 2 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.54229E-04 | -2.13864E-06 | 3.0356E-08 | -1.66397E-10 |
| 3 | -0.49162 | -7.01495E-05 | 1.30772E-06 | -1.96926E-08 | 1.29883E-10 |
| 6 | -0.31059 | -3.46405E-06 | -3.31471E-06 | 5.35894E-08 | 6.21595E-10 |
| 8 | -1.79783 | 1.50369E-04 | 3.64302E-06 | -1.23242E-07 | -6.40109E-10 |
| 12 | 0.12787 | 1.49907E-05 | 2.15949E-06 | -3.25275E-08 | -2.25635E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.7 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24.37 | mm | 0.0975 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
