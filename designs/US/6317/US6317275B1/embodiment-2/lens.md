# Camera lens, 9 elements, 148.5 mm, f/2.8

- lens: US6317275B1/embodiment-2
- source: US6317275B1
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 148.5
- f_number: 2.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Internal focusing telephoto
lens". It has 9 elements with spherical surfaces only. The focal length is 148.5 mm at f/2.8, with a
half field of 13.3 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d11 |
|---|---|---|---|
| 1 | infinity | 9.19 | 22.28 |
| 2 | 6028.2 | 11.91 | 19.56 |
| 3 | 1187.7 | 24.6 | 6.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.156 | 5.91 | 1.60311 / 60.7 | element 1 |
| 2 | -12805.839 | 0.2 | air |  |
| 3 | 47.838 | 7.33 | 1.618 / 63.4 | element 2 |
| 4 | 105.735 | 0.2 | air |  |
| 5 | 39.971 | 7.01 | 1.618 / 63.4 | element 3 |
| 6 | 96.984 | 0.28 | air |  |
| 7 | 107.696 | 3.45 | 1.64769 / 33.8 | element 4 |
| 8 | 27.846 | d8 | air |  |
| 9 | 505.01 | 3.19 | 1.80518 / 25.4 | element 5 |
| 10 | -241.61 | 3 | 1.65844 / 50.9 | element 6 |
| 11 | 60.895 | d11 | air |  |
| 12 | -67.959 | 3 | 1.57501 / 41.5 | element 7 |
| 13 | 43.747 | 8.25 | 1.56883 / 56.3 | element 8 |
| 14 | -68.712 | 10.41 | air |  |
| 15 | 93.937 | 4.42 | 1.70154 / 41.2 | element 9 |
| 16 | 929.932 | 74.085323 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 148.5 | mm | 0.594 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 74.11 | mm | 0.296 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.134 |  | 0.0013 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 11 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
