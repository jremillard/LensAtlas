# Camera lens, 8 elements, 100 mm, f/1.4

- lens: US5172274A/example-4
- source: US5172274A
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Large aperture, medium telephoto lens
system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a
half field of 14.1 degrees. The table gives it focused at infinity and at one near distance, to a
magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d15 |
|---|---|---|---|
| 1 | infinity | 21.61 | 44.165478 |
| 2 | 981.3 | 10.12 | 55.655478 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.159 | 13.94 | 1.618 / 63.4 | element 1 |
| 2 | 353.958 | 0.17 | air |  |
| 3 | 47.367 | 7.04 | 1.7725 / 49.6 | element 2 |
| 4 | 79.655 | 7.2 | air |  |
| 5 | 193.855 | 2.33 | 1.69895 / 30.1 | element 3 |
| 6 | 31.607 | d6 | air |  |
| 7 | 57.371 | 4.61 | 1.7725 / 49.6 | element 4 |
| 8 | 245.363 | 6.76 | air |  |
| 9 | -61.317 | 3.19 | 1.6668 / 33 | element 5 |
| 10 | 74.188 | 4.33 | air |  |
| 11 | -65.69 | 2.33 | 1.6727 / 32.1 | element 6 |
| 12 | 101.428 | 9.28 | 1.834 / 37.2 | element 7 |
| 13 | -57.545 | 0.12 | air |  |
| 14 | 98.095 | 5.64 | 1.7859 / 44.2 | element 8 |
| 15 | -160.255 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.19 | mm | 0.177 | printed | lens table of Example 4 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
