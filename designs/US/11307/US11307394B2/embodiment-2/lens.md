# Telephoto lens, 17 elements, 489.05 mm, f/4.12

- lens: US11307394B2/embodiment-2
- source: US11307394B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 489.05
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 17 elements with spherical surfaces only. The focal length is 489.05 mm at
f/4.12, with a half field of 2.53 degrees. The table gives it focused at infinity and at one near
distance, to a magnification of -0.57.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 | d17 | d20 |
|---|---|---|---|---|
| 1 | infinity | 42.04 | 2 | 20.93 |
| 2 | 688.74 | 2 | 60.97 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 361.237 | 11.98 | 1.53172 / 48.8 | element 1 |
| 2 | -478.352 | 71.15 | air |  |
| 3 | 161.758 | 15 | 1.43387 / 95.1 | element 2 |
| 4 | -253.462 | 0.3 | air |  |
| 5 | -241.916 | 3.7 | 1.738 / 32.3 | element 3 |
| 6 | 290.01 | 15 | air |  |
| 7 | 79.837 | 11.49 | 1.43387 / 95.1 | element 4 |
| 8 | 252.638 | 1 | air |  |
| 9 | 65.134 | 4.9 | 1.738 / 32.3 | element 5 |
| 10 | 55.888 | 42.63 | air |  |
| 11 | 83.643 | 5.16 | 1.8081 / 22.8 | element 6 |
| 12 | 151.357 | 2.5 | 1.7432 / 49.3 | element 7 |
| 13 | 58.796 | 10.68 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 65.625 | 1.8 | 1.85478 / 24.8 | element 8 |
| 16 | 50.38 | 5.86 | 1.59522 / 67.7 | element 9 |
| 17 | 3014.152 | d17 | air |  |
| 18 | 284.209 | 2 | 1.883 / 40.8 | element 10 |
| 19 | 39.9 | 3.65 | 1.5927 / 35.3 | element 11 |
| 20 | 88.228 | d20 | air |  |
| 21 | 126.917 | 4.71 | 1.85478 / 24.8 | element 12 |
| 22 | -54.977 | 1.61 | 1.6516 / 58.5 | element 13 |
| 23 | 40.679 | 5.12 | air |  |
| 24 | -59.231 | 1.5 | 1.834 / 37.2 | element 14 |
| 25 | 139.826 | 2.99 | air |  |
| 26 | 94.214 | 6.17 | 1.6134 / 44.3 | element 15 |
| 27 | -73.087 | 16.19 | air |  |
| 28 | 104.598 | 10.98 | 1.673 / 38.1 | element 16 |
| 29 | -42.14 | 1.8 | 1.8081 / 22.8 | element 17 |
| 30 | -154.278 | 86.24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 489.05 | mm | 1.96 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 86.24 | mm | 0.345 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.57 |  | 0.0057 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 14, 17, 20 of the patent change with the object distance. The table gives
  all printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
