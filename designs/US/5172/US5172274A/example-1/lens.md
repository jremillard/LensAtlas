# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US5172274A/example-1
- source: US5172274A
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Large aperture, medium telephoto lens
system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a
half field of 14.3 degrees. The table gives it focused at infinity and at one near distance, to a
magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d12 |
|---|---|---|---|
| 1 | infinity | 18.09 | 52.39512 |
| 2 | 1031.2 | 6.69 | 63.79512 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.523 | 7.3 | 1.6968 / 55.5 | element 1 |
| 2 | 152.039 | 0.18 | air |  |
| 3 | 40.942 | 8.79 | 1.7725 / 49.6 | element 2 |
| 4 | 51.223 | 4.38 | air |  |
| 5 | 74.403 | 2.11 | 1.71736 / 29.5 | element 3 |
| 6 | 29.884 | d6 | air |  |
| 7 | 39.084 | 7.13 | 1.7725 / 49.6 | element 4 |
| 8 | 89.132 | 3.12 | air |  |
| 9 | -87.13 | 2.98 | 1.68893 / 31.1 | element 5 |
| 10 | 41.858 | 7.58 | air |  |
| 11 | 88.669 | 6.75 | 1.8061 / 40.9 | element 6 |
| 12 | -68.007 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.36 | mm | 0.209 | printed | lens table of Example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 1 in text.md |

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
