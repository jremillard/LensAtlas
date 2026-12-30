# Telephoto lens, 15 elements, 180 mm, f/3.5

- lens: US9134515B2/embodiment-2
- source: US9134515B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 15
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
It has 15 elements with spherical surfaces only. The focal length is 180 mm at f/3.5, with a half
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
| 1 | infinity | 4.63 | 29.35 | 24.67 | 41.48 |
| 2 | 438.47 | 18.38 | 15.6 | 11.59 | 54.57 |
| 3 | 265.83 | 30.84 | 3.13 | 1.5 | 64.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.537 | 10.45 | 1.48749 / 70.2 | element 1 |
| 2 | -109.141 | 9.1 | air |  |
| 3 | -76.295 | 2 | 1.79504 / 28.7 | element 2 |
| 4 | 260.003 | 1.18 | air |  |
| 5 | 104.768 | 7.37 | 1.48749 / 70.2 | element 3 |
| 6 | -101.201 | 2.42 | air |  |
| 7 | 81.14 | 3.4 | 1.92286 / 18.9 | element 4 |
| 8 | 201.391 | 0.67 | air |  |
| 9 | 59.871 | 1.92 | 1.90366 / 31.3 | element 5 |
| 10 | 31.873 | 8.57 | 1.48749 / 70.2 | element 6 |
| 11 | 263.089 | d11 | air |  |
| 12 | -566.181 | 2.06 | 1.7725 / 49.6 | element 7 |
| 13 | 50.757 | 5.28 | air |  |
| 14 | -79.531 | 2.21 | 1.6516 / 58.5 | element 8 |
| 15 | 60.04 | 4.78 | 1.84666 / 23.8 | element 9 |
| 16 | -471.92 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 51.091 | 4.87 | 1.713 / 53.9 | element 10 |
| 19 | -251.359 | 0.3 | air |  |
| 20 | 47.464 | 6.89 | 1.497 / 81.5 | element 11 |
| 21 | -53.831 | 2.01 | 1.56732 / 42.8 | element 12 |
| 22 | 28.508 | d22 | air |  |
| 23 | -43.429 | 2.11 | 1.717 / 47.9 | element 13 |
| 24 | -75.505 | 0.53 | air |  |
| 25 | -64.92 | 2 | 1.717 / 47.9 | element 14 |
| 26 | -71.657 | 0.25 | air |  |
| 27 | 48.497 | 3.43 | 1.6968 / 55.5 | element 15 |
| 28 | 76.999 | 41.38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.38 | mm | 0.166 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 2 in text.md |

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
