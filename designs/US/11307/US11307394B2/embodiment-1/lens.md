# Telephoto lens, 15 elements, 584.99 mm, f/4.12

- lens: US11307394B2/embodiment-1
- source: US11307394B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 584.99
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 15 elements with spherical surfaces only. The focal length is 584.99 mm at
f/4.12, with a half field of 2.12 degrees. The table gives it focused at infinity and at one near
distance, to a magnification of -0.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 | d17 | d22 |
|---|---|---|---|---|
| 1 | infinity | 42.45 | 2 | 87.86 |
| 2 | 704.64 | 14.73 | 97.75 | 19.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 295.87 | 15.32 | 1.53172 / 48.8 | element 1 |
| 2 | -820.777 | 80 | air |  |
| 3 | 162.65 | 18.67 | 1.43387 / 95.1 | element 2 |
| 4 | -267.983 | 0.3 | air |  |
| 5 | -274.338 | 4.45 | 1.738 / 32.3 | element 3 |
| 6 | 265.772 | 15.34 | air |  |
| 7 | 101.909 | 14.7 | 1.43387 / 95.1 | element 4 |
| 8 | 502.413 | 1 | air |  |
| 9 | 70.098 | 5.3 | 1.6134 / 44.3 | element 5 |
| 10 | 64.206 | 47.22 | air |  |
| 11 | 117.719 | 7.15 | 1.89286 / 20.4 | element 6 |
| 12 | -1287.475 | 2.4 | 1.90366 / 31.3 | element 7 |
| 13 | 66.627 | 7.54 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 81.657 | 1.9 | 1.85478 / 24.8 | element 8 |
| 16 | 64.825 | 7.48 | 1.72916 / 54.7 | element 9 |
| 17 | 459.45 | d17 | air |  |
| 18 | 99.099 | 4.26 | 1.74077 / 27.8 | element 10 |
| 19 | -252.439 | 1.62 | 1.83481 / 42.7 | element 11 |
| 20 | 71.825 | 2.04 | air |  |
| 21 | 1875.835 | 1.57 | 1.72916 / 54.7 | element 12 |
| 22 | 71.309 | d22 | air |  |
| 23 | 503.096 | 2 | 1.8081 / 22.8 | element 13 |
| 24 | 105.318 | 5.17 | air |  |
| 25 | 111.733 | 8.06 | 1.738 / 32.3 | element 14 |
| 26 | -104.506 | 2.5 | 1.92286 / 18.9 | element 15 |
| 27 | -128.715 | 87.97 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 584.99 | mm | 2.34 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 87.97 | mm | 0.352 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.7 |  | 0.007 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 14, 17, 22 of the patent change with the object distance. The table gives
  all printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
