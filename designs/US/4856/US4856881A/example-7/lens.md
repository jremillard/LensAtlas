# Camera lens, 8 elements, 13.1 mm, f/1.4

- lens: US4856881A/example-7
- source: US4856881A
- example: Example 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.1
- f_number: 1.4
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of long back focal
length". It has 8 elements with spherical surfaces only. The focal length is 13.1 mm at f/1.4, with
a half field of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.01 | 3.5 | 1.80518 / 25.4 | element 1 |
| 2 | -6382.79 | 0.15 | air |  |
| 3 | 28.83 | 1.9 | 1.6968 / 55.5 | element 2 |
| 4 | 11.09 | 25.34 | air |  |
| 5 | -25.17 | 1.9 | 1.53172 / 48.9 | element 3 |
| 6 | 20.81 | 3.5 | 1.804 / 46.6 | element 4 |
| 7 | 67.17 | 7.2 | air |  |
| 8 | infinity | 1.2 | air | stop |
| 9 | -477.86 | 3.8 | 1.6968 / 55.5 | element 5 |
| 10 | -26.74 | 0.15 | air |  |
| 11 | 44.04 | 6 | 1.60311 / 60.7 | element 6 |
| 12 | -19.06 | 2.5 | 1.84666 / 23.9 | element 7 |
| 13 | -62.8 | 0.15 | air |  |
| 14 | 30.31 | 3.6 | 1.713 / 53.8 | element 8 |
| 15 | 588.56 | 14 | air |  |
| 16 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 17 | infinity | 6.123468 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- The back focal length, with the glass plate at the end counted as the same path in air: 23.68.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
