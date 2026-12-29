# Zoom lens, 12 elements, 1 mm, f/1.45

- lens: US4854684A/example-2
- source: US4854684A
- example: Example 2, in text.md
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
| 1 | 7.615 | 0.13 | 1.80518 / 25.4 | element 1 |
| 2 | 3.188 | 0.72 | 1.51633 / 64.1 | element 2 |
| 3 | -8.099 | 0.02 | air |  |
| 4 | 2.541 | 0.46 | 1.63854 / 55.4 | element 3 |
| 5 | 14.562 | 0.2 | air |  |
| 6 | -25.618 | 0.11 | 1.6968 / 55.5 | element 4 |
| 7 | 1.204 | 0.28 | air |  |
| 8 | -1.52 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.52 | 0.19 | 1.84666 / 23.9 | element 6 |
| 10 | 4.081 | 1.63 | air |  |
| 11 | infinity | 0.25 | air | stop |
| 12 | 7.405 | 0.19 | 1.65844 / 50.9 | element 7 |
| 13 | -3.567 | 0.38 | air |  |
| 14 | 1.529 | 0.32 | 1.65844 / 50.9 | element 8 |
| 15 | -6.052 | 0.03 | air |  |
| 16 | -3.108 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 5.376 | 0.72 | air |  |
| 18 | 13.951 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.582 | 0.07 | air |  |
| 20 | 2.914 | 0.29 | 1.60311 / 60.7 | element 11 |
| 21 | -2.451 | 0.02 | air |  |
| 22 | 1.65 | 0.3 | 1.713 / 53.8 | element 12 |
| 23 | -24.491 | 0.22 | air |  |
| 24 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.556422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.17 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
