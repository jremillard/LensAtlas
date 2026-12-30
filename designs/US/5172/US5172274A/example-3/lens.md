# Camera lens, 8 elements, 100 mm, f/1.7

- lens: US5172274A/example-3
- source: US5172274A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 100
- f_number: 1.7
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Large aperture, medium telephoto lens
system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/1.7, with a
half field of 14.4 degrees. The table gives it focused at infinity and at one near distance, to a
magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d15 |
|---|---|---|---|
| 1 | infinity | 20.45 | 51.691525 |
| 2 | 999.74 | 8.65 | 63.491525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.492 | 9.55 | 1.6968 / 55.5 | element 1 |
| 2 | 272.701 | 0.18 | air |  |
| 3 | 43.272 | 6.22 | 1.618 / 63.4 | element 2 |
| 4 | 69.167 | 5.86 | air |  |
| 5 | 134.352 | 2.37 | 1.6727 / 32.1 | element 3 |
| 6 | 31.963 | d6 | air |  |
| 7 | 55.743 | 3.85 | 1.7725 / 49.6 | element 4 |
| 8 | 149.341 | 6.54 | air |  |
| 9 | -64.353 | 5.4 | 1.68893 / 31.1 | element 5 |
| 10 | 69.176 | 3.63 | air |  |
| 11 | -72.361 | 2.13 | 1.64769 / 33.8 | element 6 |
| 12 | 67.813 | 8.28 | 1.834 / 37.2 | element 7 |
| 13 | -53.03 | 0.12 | air |  |
| 14 | 86.312 | 3.9 | 1.7859 / 44.2 | element 8 |
| 15 | -1007.015 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.69 | mm | 0.207 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 3 in text.md |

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
