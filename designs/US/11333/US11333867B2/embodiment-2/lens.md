# Camera lens, 11 elements, 8.01 mm, f/2.06

- lens: US11333867B2/embodiment-2
- source: US11333867B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.01
- f_number: 2.06
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens and imaging device". It has 11
elements with spherical surfaces only. The focal length is 8.01 mm at f/2.06, with a half field of
35 degrees. The table gives it focused at infinity and at 2 near distances, to a magnification of
-0.069.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d24 |
|---|---|---|---|
| 1 | infinity | 1.77 | 11.612 |
| 2 | 262.29 | 1.53 | 11.852 |
| 3 | 107.24 | 1.207 | 12.175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.925 | 1.21 | 2.001 / 29.12 | element 1 |
| 2 | 10.146 | 3.61 | air |  |
| 3 | -619.215 | 1.9 | 2.00069 / 25.46 | element 2 |
| 4 | -37.213 | d4 | air |  |
| 5 | 62.585 | 0.86 | 2.001 / 29.12 | element 3 |
| 6 | 9.148 | 1.9 | air |  |
| 7 | 1776.272 | 2.54 | 1.92119 / 23.96 | element 4 |
| 8 | -16.285 | 0.38 | air |  |
| 9 | -12.725 | 6.62 | 1.7725 / 49.62 | element 5 |
| 10 | -33.582 | 0.1 | air |  |
| 11 | 43.883 | 3.43 | 1.6516 / 58.62 | element 6 |
| 12 | -14.039 | 2.21 | air |  |
| 13 | infinity | 3.82 | air |  |
| 14 | infinity | 1.7 | air |  |
| 15 | infinity | 2.12 | air |  |
| 16 | -7.411 | 0.7 | 1.54072 / 46.97 | element 7 |
| 17 | 14.53 | 2.88 | 1.59282 / 68.62 | element 8 |
| 18 | -9.692 | 0.91 | air |  |
| 19 | 64.205 | 0.77 | 2.00069 / 25.46 | element 9 |
| 20 | 16.206 | 0.63 | air |  |
| 21 | 62.998 | 2.42 | 1.59282 / 68.62 | element 10 |
| 22 | -18.027 | 0.1 | air |  |
| 23 | 16.032 | 2.79 | 1.59282 / 68.62 | element 11 |
| 24 | -62.808 | d24 | air |  |
| 25 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.02643 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.03 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.07 |  | 0.0012 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 4, 24 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Stop: the table does not mark it. The text puts it between the second and third lens group, where
  the table has the planes 13, 14 and 15. In embodiment 4, which has the same three planes, the
  middle one is marked as the aperture.
