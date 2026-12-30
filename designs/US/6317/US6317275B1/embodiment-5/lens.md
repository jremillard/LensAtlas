# Camera lens, 9 elements, 200.02 mm, f/2.9

- lens: US6317275B1/embodiment-5
- source: US6317275B1
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 200.02
- f_number: 2.9
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Internal focusing telephoto
lens". It has 9 elements with spherical surfaces only. The focal length is 200.02 mm at f/2.9, with
a half field of 12.5 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.19.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d10 |
|---|---|---|---|
| 1 | infinity | 12.48 | 46.6 |
| 2 | 8116.6 | 16.88 | 42.2 |
| 3 | 1143.7 | 49.98 | 9.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 289.585 | 9.91 | 1.618 / 63.4 | element 1 |
| 2 | -615.872 | 0.2 | air |  |
| 3 | 95.402 | 9.28 | 1.618 / 63.4 | element 2 |
| 4 | 167.703 | 0.2 | air |  |
| 5 | 55.448 | 11.47 | 1.804 / 46.6 | element 3 |
| 6 | 99.24 | 4.5 | 1.69895 / 30.1 | element 4 |
| 7 | 41.359 | d7 | air |  |
| 8 | -2728.426 | 4.63 | 1.80518 / 25.4 | element 5 |
| 9 | -383.573 | 4 | 1.48749 / 70.2 | element 6 |
| 10 | 84.727 | d10 | air |  |
| 11 | -105.821 | 5 | 1.71736 / 29.5 | element 7 |
| 12 | 89.702 | 13 | 1.6968 / 55.5 | element 8 |
| 13 | -128.014 | 30 | air |  |
| 14 | 240.43 | 11 | 1.8061 / 33.3 | element 9 |
| 15 | -240.43 | 94.110732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200.02 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 94.15 | mm | 0.377 | printed | lens table of Embodiment 5 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 5 in text.md |
| magnification_3 | magnification | position 3 | -0.194 |  | 0.0019 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 7, 10 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
