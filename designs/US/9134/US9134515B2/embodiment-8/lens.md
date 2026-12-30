# Camera lens, 16 elements, 65 mm, f/2.9

- lens: US9134515B2/embodiment-8
- source: US9134515B2
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 65
- f_number: 2.9
- half_field_deg: 18.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 16 elements with spherical surfaces only. The focal length is 65 mm at f/2.9, with a half field
of 18.41 degrees. The table gives it focused at infinity and at 2 near distances, to a magnification
of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d13 | d18 | d19 | d24 | d29 |
|---|---|---|---|---|---|---|
| 1 | infinity | 1.14 | 14.18 | 23.98 | 2.15 | 38.188541 |
| 2 | 128.74 | 6.33 | 1.5 | 14.5 | 9.64 | 47.618541 |
| 3 | 63.88 | 13.24 | 1 | 1 | 26.71 | 37.788541 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.133 | 1.39 | 1.6935 / 53.2 | element 1 |
| 2 | 26.771 | 6.79 | air |  |
| 3 | 123.853 | 3.34 | 1.8061 / 40.9 | element 2 |
| 4 | -187.164 | 0.39 | air |  |
| 5 | 45.014 | 0.74 | 1.84666 / 23.8 | element 3 |
| 6 | 27.353 | 7.39 | 1.72916 / 54.7 | element 4 |
| 7 | -83.067 | 1.14 | air |  |
| 8 | -107.883 | 0.73 | 1.72047 / 34.7 | element 5 |
| 9 | 42.976 | 0 | air |  |
| 10 | 42.976 | 1.76 | 1.84666 / 23.8 | element 6 |
| 11 | 116.073 | 1.86 | air |  |
| 12 | -337.329 | 1 | 1.84666 / 23.8 | element 7 |
| 13 | -309.249 | d13 | air |  |
| 14 | -252.84 | 1.23 | 1.804 / 46.6 | element 8 |
| 15 | 33.677 | 4.14 | air |  |
| 16 | -28.209 | 1.25 | 1.64769 / 33.8 | element 9 |
| 17 | 36.175 | 6.53 | 1.85026 / 32.3 | element 10 |
| 18 | -31.782 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 86.014 | 4.77 | 1.6516 / 58.5 | element 11 |
| 21 | -50.917 | 0.13 | air |  |
| 22 | 72.983 | 5.9 | 1.63854 / 55.4 | element 12 |
| 23 | -37.418 | 1.98 | 1.84666 / 23.8 | element 13 |
| 24 | 1317.513 | d24 | air |  |
| 25 | -131.534 | 1.1 | 1.72916 / 54.7 | element 14 |
| 26 | 24.139 | 3.52 | 1.7552 / 27.5 | element 15 |
| 27 | 35.111 | 3.53 | air |  |
| 28 | 39.172 | 4.83 | 1.58313 / 59.4 | element 16 |
| 29 | 465.119 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65 | mm | 0.26 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.2 | mm | 0.153 | printed | lens table of Embodiment 8 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 8 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 13, 18, 19, 24 of the patent change with the object distance. The table
  gives all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
