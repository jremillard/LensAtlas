# Camera lens, 8 elements, 100 mm, f/1.4

- lens: US5172274A/example-5
- source: US5172274A
- example: Example 5, in text.md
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
| 1 | infinity | 22.31 | 44.191886 |
| 2 | 980.51 | 10.69 | 55.811886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.48 | 13.15 | 1.72916 / 54.7 | element 1 |
| 2 | 246.706 | 0.28 | air |  |
| 3 | 46.202 | 7.38 | 1.72916 / 54.7 | element 2 |
| 4 | 74.871 | 5.88 | air |  |
| 5 | 163.183 | 2.33 | 1.71736 / 29.5 | element 3 |
| 6 | 30.896 | d6 | air |  |
| 7 | 60.755 | 4.56 | 1.7725 / 49.6 | element 4 |
| 8 | 290.947 | 6.94 | air |  |
| 9 | -59.387 | 3.77 | 1.68893 / 31.1 | element 5 |
| 10 | 80.601 | 4.04 | air |  |
| 11 | -69.419 | 2.33 | 1.6727 / 32.1 | element 6 |
| 12 | 94.667 | 9.31 | 1.834 / 37.2 | element 7 |
| 13 | -60.204 | 0.12 | air |  |
| 14 | 110.139 | 5.69 | 1.8061 / 40.9 | element 8 |
| 15 | -133.433 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.22 | mm | 0.177 | printed | lens table of Example 5 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 5 in text.md |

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
