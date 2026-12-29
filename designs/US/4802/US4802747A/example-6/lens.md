# Zoom lens, 12 elements, 1 mm, f/1.45

- lens: US4802747A/example-6
- source: US4802747A
- example: Example 6, in text.md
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
| 1 | 6.231 | 0.13 | 1.80518 / 25.4 | element 1 |
| 2 | 3.122 | 0.66 | 1.51633 / 64.1 | element 2 |
| 3 | -7.737 | 0.02 | air |  |
| 4 | 2.603 | 0.37 | 1.63854 / 55.4 | element 3 |
| 5 | 10.494 | 0.2 | air |  |
| 6 | -124.354 | 0.11 | 1.6968 / 55.5 | element 4 |
| 7 | 1.204 | 0.29 | air |  |
| 8 | -1.466 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.466 | 0.19 | 1.84666 / 23.9 | element 6 |
| 10 | 3.813 | 1.65 | air |  |
| 11 | infinity | 0.25 | air | stop |
| 12 | 4.762 | 0.19 | 1.65844 / 50.9 | element 7 |
| 13 | -4.762 | 0.22 | air |  |
| 14 | 1.642 | 0.31 | 1.65844 / 50.9 | element 8 |
| 15 | -6.369 | 0.03 | air |  |
| 16 | -3.206 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 3.206 | 0.94 | air |  |
| 18 | 11.269 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.829 | 0.08 | air |  |
| 20 | 3.543 | 0.31 | 1.62299 / 58.2 | element 11 |
| 21 | -2.567 | 0.02 | air |  |
| 22 | 1.559 | 0.39 | 1.713 / 53.8 | element 12 |
| 23 | -24.059 | 0.22 | air |  |
| 24 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.69866 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.31 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
