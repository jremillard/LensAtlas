# Zoom lens, 12 elements, 1 mm, f/1.45

- lens: US4802747A/example-4
- source: US4802747A
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.45
- half_field_deg: 23.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 1 mm at f/1.45, with a half field of 23.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.15 | 0.13 | 1.80518 / 25.4 | element 1 |
| 2 | 3.078 | 0.67 | 1.51633 / 64.1 | element 2 |
| 3 | -7.909 | 0.02 | air |  |
| 4 | 2.611 | 0.35 | 1.63854 / 55.4 | element 3 |
| 5 | 10.892 | 0.21 | air |  |
| 6 | -51.618 | 0.11 | 1.6935 / 53.2 | element 4 |
| 7 | 1.194 | 0.29 | air |  |
| 8 | -1.456 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.456 | 0.19 | 1.84666 / 23.9 | element 6 |
| 10 | 3.979 | 1.64 | air |  |
| 11 | infinity | 0.25 | air | stop |
| 12 | 4.572 | 0.19 | 1.66672 / 48.3 | element 7 |
| 13 | -4.572 | 0.22 | air |  |
| 14 | 1.615 | 0.31 | 1.65844 / 50.9 | element 8 |
| 15 | -6.197 | 0.03 | air |  |
| 16 | -3.194 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 3.194 | 0.88 | air |  |
| 18 | 11.948 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.751 | 0.07 | air |  |
| 20 | 3.142 | 0.31 | 1.60311 / 60.7 | element 11 |
| 21 | -2.509 | 0.02 | air |  |
| 22 | 1.553 | 0.38 | 1.713 / 53.8 | element 12 |
| 23 | -22.722 | 0.22 | air |  |
| 24 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.643588 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.25 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
