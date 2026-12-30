# Camera lens, 7 elements, 100 mm, f/1.8

- lens: US5172274A/example-2
- source: US5172274A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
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
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a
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

| position | object distance | d6 | d13 |
|---|---|---|---|
| 1 | infinity | 17.98 | 50.627463 |
| 2 | 1029.7 | 6.6 | 62.007463 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.558 | 6.78 | 1.6968 / 55.5 | element 1 |
| 2 | 141.167 | 0.18 | air |  |
| 3 | 43.158 | 9.6 | 1.7725 / 49.6 | element 2 |
| 4 | 54.42 | 3.75 | air |  |
| 5 | 68.388 | 2.11 | 1.72825 / 28.5 | element 3 |
| 6 | 31.079 | d6 | air |  |
| 7 | 39.848 | 7.59 | 1.7725 / 49.6 | element 4 |
| 8 | 105.369 | 2.65 | air |  |
| 9 | -114.402 | 4.7 | 1.64769 / 33.8 | element 5 |
| 10 | 37.269 | 8.74 | air |  |
| 11 | 140.743 | 1.76 | 1.69895 / 30.1 | element 6 |
| 12 | 36.297 | 7.13 | 1.834 / 37.2 | element 7 |
| 13 | -82.064 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.65 | mm | 0.203 | printed | lens table of Example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 2 in text.md |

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
