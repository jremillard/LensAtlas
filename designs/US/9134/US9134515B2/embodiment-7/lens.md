# Telephoto lens, 16 elements, 135 mm, f/2.8

- lens: US9134515B2/embodiment-7
- source: US9134515B2
- example: Embodiment 7, in text.md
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
| 1 | infinity | 3.44 | 29.99 | 0.99 | 1.3 | 20.91 | 25.09 |
| 2 | 331.59 | 18.57 | 14.85 | 0.99 | 1.3 | 10.15 | 35.84 |
| 3 | 202.69 | 32.43 | 1 | 0.99 | 1.3 | 0.99 | 45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.789 | 7.87 | 1.48749 / 70.2 | element 1 |
| 2 | -69.054 | 3.69 | air |  |
| 3 | -59.507 | 1.8 | 1.801 / 35 | element 2 |
| 4 | 268.607 | 1 | air |  |
| 5 | 118.029 | 7.52 | 1.497 / 81.5 | element 3 |
| 6 | -81.79 | 0.49 | air |  |
| 7 | 108.264 | 3.82 | 1.71736 / 29.5 | element 4 |
| 8 | 36766.973 | 0.5 | air |  |
| 9 | 56.536 | 1.65 | 1.834 / 37.2 | element 5 |
| 10 | 34.096 | 8.77 | 1.48749 / 70.2 | element 6 |
| 11 | 609.617 | d11 | air |  |
| 12 | -223.964 | 1.49 | 1.7725 / 49.6 | element 7 |
| 13 | 58.252 | 4.87 | air |  |
| 14 | -117.38 | 2.2 | 1.6516 / 58.5 | element 8 |
| 15 | 57.743 | 4.84 | 1.84666 / 23.8 | element 9 |
| 16 | -1008.969 | d16 | air |  |
| 17 | -973.22 | 2.74 | 1.63854 / 55.4 | element 10 |
| 18 | -112.404 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -602.59 | 1.49 | 1.53172 / 48.8 | element 11 |
| 21 | 180.195 | d21 | air |  |
| 22 | 46.644 | 6.25 | 1.72916 / 54.7 | element 12 |
| 23 | -260.864 | 0.27 | air |  |
| 24 | 46.599 | 7.76 | 1.497 / 81.5 | element 13 |
| 25 | -49.232 | 1.65 | 1.56732 / 42.8 | element 14 |
| 26 | 24.734 | d26 | air |  |
| 27 | -37.691 | 1.6 | 1.60342 / 38 | element 15 |
| 28 | -71.648 | 0.25 | air |  |
| 29 | 41.962 | 3.09 | 1.72916 / 54.7 | element 16 |
| 30 | 56.928 | 46.35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 135 | mm | 0.54 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.35 | mm | 0.185 | printed | lens table of Embodiment 7 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 7 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 7 in text.md |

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
