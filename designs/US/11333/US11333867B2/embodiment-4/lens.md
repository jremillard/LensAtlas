# Camera lens, 11 elements, 8.01 mm, f/2.06

- lens: US11333867B2/embodiment-4
- source: US11333867B2
- example: Embodiment 4, in text.md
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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d22 |
|---|---|---|---|
| 1 | infinity | 2.216 | 11.505 |
| 2 | 262.07 | 1.975 | 11.747 |
| 3 | 107.76 | 1.65 | 12.071 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.157 | 0.73 | 1.95 / 29.37 | element 1 |
| 2 | 9.576 | 3.97 | air |  |
| 3 | -226.633 | 2.82 | 2.00069 / 25.46 | element 2 |
| 4 | -36.96 | d4 | air |  |
| 5 | 733.452 | 0.7 | 1.804 / 46.53 | element 3 |
| 6 | 9.923 | 2.66 | air |  |
| 7 | 827.747 | 7.5 | 2.00069 / 25.46 | element 4 |
| 8 | -7.398 | 4.97 | 1.84666 / 23.78 | element 5 |
| 9 | -118.569 | 0.1 | air |  |
| 10 | 14.777 | 2.73 | 1.51633 / 64.14 | element 6 |
| 11 | -22.375 | 1.49 | air |  |
| 12 | infinity | 3.12 | air |  |
| 13 | infinity | 2.02 | air | stop |
| 14 | infinity | 1.51 | air |  |
| 15 | -7.247 | 2.76 | 1.51742 / 52.43 | element 7 |
| 16 | 31.705 | 2.42 | 1.618 / 63.33 | element 8 |
| 17 | -11.024 | 0.1 | air |  |
| 18 | 120.757 | 0.7 | 2.00069 / 25.46 | element 9 |
| 19 | 11.681 | 2.72 | 1.497 / 81.54 | element 10 |
| 20 | -18.537 | 0.1 | air |  |
| 21 | 21.757 | 1.74 | 1.95375 / 32.33 | element 11 |
| 22 | -418.039 | d22 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.044247 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.03 |  | 0.0006 | printed | lens table of Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -0.07 |  | 0.0014 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 22 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
