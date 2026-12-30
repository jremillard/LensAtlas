# Telephoto lens, 14 elements, 180 mm, f/3.5

- lens: US9134515B2/embodiment-1
- source: US9134515B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 180
- f_number: 3.5
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus".
It has 14 elements with spherical surfaces only. The focal length is 180 mm at f/3.5, with a half
field of 6.85 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d16 | d17 | d22 |
|---|---|---|---|---|---|
| 1 | infinity | 2.86 | 26.22 | 24.35 | 24.12 |
| 2 | 430.68 | 15.68 | 13.4 | 14.39 | 34.07 |
| 3 | 255.5 | 26.93 | 2.15 | 4.13 | 44.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.576 | 8.18 | 1.48749 / 70.2 | element 1 |
| 2 | -110.539 | 10.36 | air |  |
| 3 | -73.147 | 2 | 1.8 / 29.9 | element 2 |
| 4 | 221.575 | 1.2 | air |  |
| 5 | 110.193 | 7.32 | 1.497 / 81.5 | element 3 |
| 6 | -89.131 | 0.5 | air |  |
| 7 | 78.003 | 3.86 | 1.84666 / 23.8 | element 4 |
| 8 | 296.657 | 0.5 | air |  |
| 9 | 61.55 | 1.62 | 1.834 / 37.2 | element 5 |
| 10 | 30.847 | 8.28 | 1.48749 / 70.2 | element 6 |
| 11 | 431.727 | d11 | air |  |
| 12 | -419.085 | 1.6 | 1.7725 / 49.6 | element 7 |
| 13 | 54.622 | 4.69 | air |  |
| 14 | -96.549 | 1.6 | 1.6516 / 58.5 | element 8 |
| 15 | 51.384 | 4.43 | 1.84666 / 23.8 | element 9 |
| 16 | 1016.285 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 41.749 | 6.24 | 1.713 / 53.9 | element 10 |
| 19 | -474.707 | 1.2 | air |  |
| 20 | 59.897 | 7.05 | 1.497 / 81.5 | element 11 |
| 21 | -45.125 | 2.01 | 1.56732 / 42.8 | element 12 |
| 22 | 24.855 | d22 | air |  |
| 23 | -31.673 | 2.5 | 1.7725 / 49.6 | element 13 |
| 24 | -38.796 | 5 | air |  |
| 25 | 53.811 | 3.33 | 1.63854 / 55.4 | element 14 |
| 26 | 93.387 | 64.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 64.01 | mm | 0.256 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 11, 16, 17, 22 of the patent change with the object distance. The table
  gives all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
