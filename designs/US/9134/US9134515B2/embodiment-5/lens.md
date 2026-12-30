# Telephoto lens, 16 elements, 135 mm, f/2.8

- lens: US9134515B2/embodiment-5
- source: US9134515B2
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 135
- f_number: 2.8
- half_field_deg: 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus".
It has 16 elements with spherical surfaces only. The focal length is 135 mm at f/2.8, with a half
field of 9.1 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.1 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d16 | d18 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 3.6 | 30.06 | 0.99 | 1.49 | 20.33 | 25.34 |
| 2 | 333.39 | 18.72 | 14.94 | 0.99 | 1.49 | 9.5 | 36.17 |
| 3 | 204.8 | 32.66 | 1 | 0.99 | 1.49 | 0.99 | 44.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.868 | 7.98 | 1.48749 / 70.2 | element 1 |
| 2 | -76.348 | 4.79 | air |  |
| 3 | -63.297 | 1.8 | 1.8061 / 33.3 | element 2 |
| 4 | 358.013 | 1 | air |  |
| 5 | 120.926 | 7.44 | 1.497 / 81.5 | element 3 |
| 6 | -87.964 | 0.5 | air |  |
| 7 | 155.327 | 3.15 | 1.85026 / 32.3 | element 4 |
| 8 | -2968.645 | 0.5 | air |  |
| 9 | 54.599 | 1.39 | 1.83481 / 42.7 | element 5 |
| 10 | 34.37 | 8.79 | 1.48749 / 70.2 | element 6 |
| 11 | 451.321 | d11 | air |  |
| 12 | -209.457 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 55.859 | 5.21 | air |  |
| 14 | -92.666 | 2.2 | 1.6516 / 58.5 | element 8 |
| 15 | 61.676 | 4.85 | 1.84666 / 23.8 | element 9 |
| 16 | -389.649 | d16 | air |  |
| 17 | 634.438 | 3.41 | 1.60311 / 60.6 | element 10 |
| 18 | -107.021 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -393.543 | 1.5 | 1.53172 / 48.8 | element 11 |
| 21 | 187.526 | d21 | air |  |
| 22 | 47.021 | 6.21 | 1.72916 / 54.7 | element 12 |
| 23 | -266.925 | 0.28 | air |  |
| 24 | 49.196 | 7.61 | 1.497 / 81.5 | element 13 |
| 25 | -49.302 | 1.6 | 1.56732 / 42.8 | element 14 |
| 26 | 25.28 | d26 | air |  |
| 27 | -37.909 | 1.6 | 1.60342 / 38 | element 15 |
| 28 | -76.83 | 0.25 | air |  |
| 29 | 44.101 | 3.16 | 1.72916 / 54.7 | element 16 |
| 30 | 63.337 | 46.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 135 | mm | 0.54 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.5 | mm | 0.186 | printed | lens table of Embodiment 5 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 5 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 11, 16, 18, 19, 21, 26 of the patent change with the object distance. The
  table gives all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
