# Camera lens, 16 elements, 51.6 mm, f/3.5

- lens: US4695133A/example-3
- source: US4695133A
- example: Example 3, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 3.5
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "High range zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 51.6 mm at f/3.5, with a half field of 22.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.87 | 2.8 | 1.70154 / 41.2 | element 1 |
| 2 | 66.65 | 8 | 1.43387 / 95.1 | element 2 |
| 3 | -88.76 | 0.1 | air |  |
| 4 | 55.3 | 4.8 | 1.48749 / 70.1 | element 3 |
| 5 | 220.49 | 0.553 | air |  |
| 6 | 128.9 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 33.31 | 8.72 | air |  |
| 8 | -31.98 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | -3796.77 | 0.07 | air |  |
| 10 | 164.63 | 3.7 | 1.84666 / 23.9 | element 6 |
| 11 | -56.34 | 0.59 | air |  |
| 12 | -43.48 | 1.5 | 1.618 / 63.4 | element 7 |
| 13 | -91.49 | 44.338 | air |  |
| 14 | 136.24 | 3.2 | 1.60311 / 60.7 | element 8 |
| 15 | -148.64 | 0.1 | air |  |
| 16 | 62.5 | 3.5 | 1.6516 / 58.6 | element 9 |
| 17 | 406.19 | 0.1 | air |  |
| 18 | 38.27 | 6.9 | 1.48749 / 70.1 | element 10 |
| 19 | -72.18 | 6.71 | 1.69895 / 30.1 | element 11 |
| 20 | 19.53 | 6.43 | 1.84666 / 23.9 | element 12 |
| 21 | 27.06 | 8.5 | air |  |
| 22 | -148.35 | 3 | 1.7352 / 41.1 | element 13 |
| 23 | -54.48 | 2 | air |  |
| 24 | 92.62 | 1.5 | 1.744 / 44.7 | element 14 |
| 25 | 25.57 | 5 | 1.56384 / 60.7 | element 15 |
| 26 | 150.85 | 0.08 | air |  |
| 27 | 37.91 | 3 | 1.6968 / 55.5 | element 16 |
| 28 | 55.36 | 62.873823 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 13, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
