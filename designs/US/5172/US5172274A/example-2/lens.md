# Camera lens, 7 elements, 100 mm, f/1.8

- lens: US5172274A/example-2
- source: US5172274A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Large aperture, medium telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a
half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.558 | 6.78 | 1.6968 / 55.5 | element 1 |
| 2 | 141.167 | 0.18 | air |  |
| 3 | 43.158 | 9.6 | 1.7725 / 49.6 | element 2 |
| 4 | 54.42 | 3.75 | air |  |
| 5 | 68.388 | 2.11 | 1.72825 / 28.5 | element 3 |
| 6 | 31.079 | 17.98 | air |  |
| 7 | 39.848 | 7.59 | 1.7725 / 49.6 | element 4 |
| 8 | 105.369 | 2.65 | air |  |
| 9 | -114.402 | 4.7 | 1.64769 / 33.8 | element 5 |
| 10 | 37.269 | 8.74 | air |  |
| 11 | 140.743 | 1.76 | 1.69895 / 30.1 | element 6 |
| 12 | 36.297 | 7.13 | 1.834 / 37.2 | element 7 |
| 13 | -82.064 | 50.627463 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 50.65 | mm | 0.203 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
