# Camera lens, 9 elements, 100.46 mm, f/2.8

- lens: US4770516A/example-3
- source: US4770516A
- example: Example 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 100.46
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system capable
of closeup shooting". It has 9 elements with spherical surfaces only. The focal length is 100.46 mm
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
| 1 | infinity | 2 |
| 2 | 140.63 | 32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.428 | 4.003 | 1.804 / 46.6 | element 1 |
| 2 | -828.516 | 0.15 | air |  |
| 3 | 34.419 | 4 | 1.83481 / 42.7 | element 2 |
| 4 | 84.536 | 4.046 | air |  |
| 5 | 1726.841 | 1.5 | 1.78472 / 25.7 | element 3 |
| 6 | 27.243 | 7.784 | air |  |
| 7 | -27.071 | 1.8 | 1.72825 / 28.5 | element 4 |
| 8 | -92.45 | 3.632 | 1.834 / 37.2 | element 5 |
| 9 | -34.908 | 0.15 | air |  |
| 10 | 149.627 | 3.777 | 1.7725 / 49.7 | element 6 |
| 11 | -60.691 | d11 | air |  |
| 12 | 124.956 | 3.182 | 1.80518 / 25.4 | element 7 |
| 13 | -65.902 | 0.485 | air |  |
| 14 | -66.592 | 1.5 | 1.883 / 40.8 | element 8 |
| 15 | 34.039 | 23.902 | air |  |
| 16 | 42.722 | 3.984 | 1.51633 / 64.1 | element 9 |
| 17 | 106.221 | 40.319885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.46 | mm | 0.402 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.32 | mm | 0.161 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | lens table of Example 3 in text.md |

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
