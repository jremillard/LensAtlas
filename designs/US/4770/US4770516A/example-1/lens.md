# Camera lens, 9 elements, 100.18 mm, f/2.8

- lens: US4770516A/example-1
- source: US4770516A
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 100.18
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system capable
of closeup shooting". It has 9 elements with spherical surfaces only. The focal length is 100.18 mm
at f/2.8, with a half field of 12.2 degrees. The table gives it focused at infinity and at one near
distance, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d11 |
|---|---|---|
| 1 | infinity | 2.5 |
| 2 | 143.4 | 48.587 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.764 | 4.3 | 1.7859 / 44.2 | element 1 |
| 2 | 473.491 | 4.773 | air |  |
| 3 | 31.18 | 4.8 | 1.8061 / 40.9 | element 2 |
| 4 | 75.635 | 1.8 | air |  |
| 5 | 152.788 | 1.5 | 1.80518 / 25.4 | element 3 |
| 6 | 25.817 | 11.674 | air |  |
| 7 | -24.386 | 1.8 | 1.74 / 28.3 | element 4 |
| 8 | -83.74 | 4.5 | 1.8061 / 40.9 | element 5 |
| 9 | -32.411 | 0.15 | air |  |
| 10 | 250.715 | 4.602 | 1.72 / 42 | element 6 |
| 11 | -54.589 | d11 | air |  |
| 12 | -906.318 | 3.701 | 1.80518 / 25.4 | element 7 |
| 13 | -67.189 | 5.356 | air |  |
| 14 | -51.897 | 1.5 | 1.8061 / 40.9 | element 8 |
| 15 | 47.12 | 10.398 | air |  |
| 16 | 50.044 | 5.428 | 1.51633 / 64.1 | element 9 |
| 17 | -466.238 | 45.515621 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.18 | mm | 0.401 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.51 | mm | 0.182 | printed | lens table of Example 1 in text.md |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
