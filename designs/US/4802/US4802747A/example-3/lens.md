# Zoom lens, 12 elements, 1 mm, f/1.45

- lens: US4802747A/example-3
- source: US4802747A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.45
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 1 mm at f/1.45, with a half field of 24.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.724 | 0.2 | 1.80518 / 25.4 | element 1 |
| 2 | 3.095 | 0.71 | 1.51633 / 64.1 | element 2 |
| 3 | -9.21 | 0.02 | air |  |
| 4 | 3.013 | 0.37 | 1.63854 / 55.4 | element 3 |
| 5 | 11.694 | 0.18 | air |  |
| 6 | 37.832 | 0.11 | 1.6968 / 55.5 | element 4 |
| 7 | 1.249 | 0.34 | air |  |
| 8 | -1.592 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.612 | 0.21 | 1.84666 / 23.9 | element 6 |
| 10 | 4.836 | 1.57 | air |  |
| 11 | infinity | 0.28 | air | stop |
| 12 | 12.531 | 0.18 | 1.65844 / 50.9 | element 7 |
| 13 | -3.442 | 0.23 | air |  |
| 14 | 1.419 | 0.32 | 1.65844 / 50.9 | element 8 |
| 15 | -5.009 | 0.03 | air |  |
| 16 | -2.802 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 2.602 | 0.75 | air |  |
| 18 | 6.791 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.709 | 0.12 | air |  |
| 20 | 4.441 | 0.32 | 1.60311 / 60.7 | element 11 |
| 21 | -2.288 | 0.02 | air |  |
| 22 | 1.648 | 0.44 | 1.6968 / 55.5 | element 12 |
| 23 | -7.174 | 0.23 | air |  |
| 24 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.605748 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
