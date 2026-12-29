# Camera lens, 7 elements, 35.6 mm, f/2.8

- lens: US4830474A/example-3
- source: US4830474A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.6
- f_number: 2.8
- half_field_deg: 31.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 7 elements with spherical surfaces only. The focal length is 35.6 mm at f/2.8, with a half field
of 31.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.285 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6 | 3.28 | 1.7725 / 49.6 | element 1 |
| 2 | 127.73 | 0.97 | air |  |
| 3 | -60.21 | 1.35 | 1.62588 / 35.7 | element 2 |
| 4 | 20.49 | 1.79 | air |  |
| 5 | -39.22 | 1.39 | 1.57099 / 50.8 | element 3 |
| 6 | 57.97 | 2.71 | 1.7725 / 49.6 | element 4 |
| 7 | -26.93 | 1.77 | air |  |
| 8 | infinity | 2.19 | air | stop |
| 9 | 19.78 | 2.6 | 1.834 / 37.2 | element 5 |
| 10 | -103.02 | 0.83 | air |  |
| 11 | -26.64 | 1.47 | 1.71736 / 29.5 | element 6 |
| 12 | 21.09 | 1.67 | air |  |
| 13 | -30.68 | 3.01 | 1.6935 / 50.3 | element 7 |
| 14 | -14.88 | 25.692203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.6 | mm | 0.142 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
