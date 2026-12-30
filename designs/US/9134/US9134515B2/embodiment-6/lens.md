# Telephoto lens, 16 elements, 135 mm, f/2.8

- lens: US9134515B2/embodiment-6
- source: US9134515B2
- example: Embodiment 6, in text.md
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
| 1 | infinity | 3.31 | 29.82 | 0.99 | 1.24 | 21.46 | 25.7 |
| 2 | 330.67 | 18.38 | 14.75 | 0.99 | 1.24 | 10.4 | 36.76 |
| 3 | 202.15 | 32.13 | 1 | 0.99 | 1.24 | 0.99 | 46.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.488 | 7.75 | 1.48749 / 70.2 | element 1 |
| 2 | -74.609 | 5.03 | air |  |
| 3 | -61.101 | 1.8 | 1.801 / 35 | element 2 |
| 4 | 306.679 | 1.32 | air |  |
| 5 | 119.833 | 7.31 | 1.497 / 81.5 | element 3 |
| 6 | -82.715 | 0.49 | air |  |
| 7 | 125.341 | 3.48 | 1.7495 / 35.3 | element 4 |
| 8 | -5142.737 | 0.49 | air |  |
| 9 | 56.007 | 1.39 | 1.83481 / 42.7 | element 5 |
| 10 | 34.363 | 8.77 | 1.48749 / 70.2 | element 6 |
| 11 | 760.172 | d11 | air |  |
| 12 | -219.686 | 1.49 | 1.7725 / 49.6 | element 7 |
| 13 | 58.523 | 5.02 | air |  |
| 14 | -102.231 | 2.2 | 1.6516 / 58.5 | element 8 |
| 15 | 60.965 | 4.81 | 1.84666 / 23.8 | element 9 |
| 16 | -546.173 | d16 | air |  |
| 17 | -3134.02 | 2.9 | 1.63854 / 55.4 | element 10 |
| 18 | -112.421 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -781.481 | 1.49 | 1.53172 / 48.8 | element 11 |
| 21 | 167.387 | d21 | air |  |
| 22 | 46.777 | 6.18 | 1.72916 / 54.7 | element 12 |
| 23 | -270.493 | 0.27 | air |  |
| 24 | 47.646 | 7.63 | 1.497 / 81.5 | element 13 |
| 25 | -49.702 | 1.6 | 1.56732 / 42.8 | element 14 |
| 26 | 25.053 | d26 | air |  |
| 27 | -38.414 | 1.6 | 1.60342 / 38 | element 15 |
| 28 | -76.024 | 0.25 | air |  |
| 29 | 42.858 | 3.14 | 1.72916 / 54.7 | element 16 |
| 30 | 59.608 | 46.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 135 | mm | 0.54 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.01 | mm | 0.184 | printed | lens table of Embodiment 6 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 6 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 6 in text.md |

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
