# Camera lens, 8 elements, 13.3 mm, f/1.4

- lens: US4856881A/example-1
- source: US4856881A
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.3
- f_number: 1.4
- half_field_deg: 22.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of long back focal
length". It has 8 elements with spherical surfaces only. The focal length is 13.3 mm at f/1.4, with
a half field of 22.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.67 | 3.7 | 1.80518 / 25.4 | element 1 |
| 2 | -270.27 | 0.15 | air |  |
| 3 | 41.09 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 14.44 | 15.7 | air |  |
| 5 | -12.51 | 3.35 | 1.51633 / 64.1 | element 3 |
| 6 | -27.97 | 16.77 | air |  |
| 7 | infinity | 2.7 | air | stop |
| 8 | 251.74 | 4.4 | 1.7725 / 49.6 | element 4 |
| 9 | -50.31 | 0.15 | air |  |
| 10 | 20.45 | 4.3 | 1.60311 / 60.7 | element 5 |
| 11 | 137.06 | 1.7 | 1.84666 / 23.9 | element 6 |
| 12 | 18.96 | 3.6 | air |  |
| 13 | 83.01 | 3.5 | 1.60311 / 60.7 | element 7 |
| 14 | -46.63 | 0.15 | air |  |
| 15 | 20.95 | 3.7 | 1.60311 / 60.7 | element 8 |
| 16 | 215.29 | 14 | air |  |
| 17 | infinity | 5.4 | 1.51633 / 64.1 |  |
| 18 | infinity | 7.038539 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.3 | mm | 0.0532 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- The back focal length, with the glass plate at the end counted as the same path in air: 24.61.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
