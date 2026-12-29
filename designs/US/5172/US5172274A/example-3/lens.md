# Camera lens, 8 elements, 100 mm, f/1.7

- lens: US5172274A/example-3
- source: US5172274A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.7
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Large aperture, medium telephoto lens
system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/1.7, with a
half field of 14.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.492 | 9.55 | 1.6968 / 55.5 | element 1 |
| 2 | 272.701 | 0.18 | air |  |
| 3 | 43.272 | 6.22 | 1.618 / 63.4 | element 2 |
| 4 | 69.167 | 5.86 | air |  |
| 5 | 134.352 | 2.37 | 1.6727 / 32.1 | element 3 |
| 6 | 31.963 | 20.45 | air |  |
| 7 | 55.743 | 3.85 | 1.7725 / 49.6 | element 4 |
| 8 | 149.341 | 6.54 | air |  |
| 9 | -64.353 | 5.4 | 1.68893 / 31.1 | element 5 |
| 10 | 69.176 | 3.63 | air |  |
| 11 | -72.361 | 2.13 | 1.64769 / 33.8 | element 6 |
| 12 | 67.813 | 8.28 | 1.834 / 37.2 | element 7 |
| 13 | -53.03 | 0.12 | air |  |
| 14 | 86.312 | 3.9 | 1.7859 / 44.2 | element 8 |
| 15 | -1007.015 | 51.691525 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 51.69 | mm | 0.207 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
