# Telephoto lens, 14 elements, 8.28 mm, f/1.4

- lens: US4998809A/example-1
- source: US4998809A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.28
- f_number: 1.4
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Image-stabilizing optical device". It
has 14 elements with spherical surfaces only. The focal length is 8.28 mm at f/1.4, with a half
field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.07 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 45.63 | 9.3 | 1.60311 / 60.7 | element 2 |
| 3 | -163.62 | 0.15 | air |  |
| 4 | 40.88 | 5 | 1.62299 / 58.1 | element 3 |
| 5 | 121.42 | 1.19 | air |  |
| 6 | 163.97 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 14.67 | 4.54 | air |  |
| 8 | -18.14 | 1 | 1.71299 / 53.8 | element 5 |
| 9 | 17.54 | 3.5 | 1.84666 / 23.9 | element 6 |
| 10 | -93.94 | 35.46 | air |  |
| 11 | -24.06 | 1 | 1.6968 / 55.5 | element 7 |
| 12 | -134.02 | 3.44 | air |  |
| 13 | 105.88 | 3.9 | 1.71299 / 53.8 | element 8 |
| 14 | -27.07 | 1.3 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 38.07 | 3.2 | 1.62299 / 58.1 | element 9 |
| 17 | -156.99 | 1.85 | air |  |
| 18 | -24.96 | 1.2 | 1.84666 / 23.9 | element 10 |
| 19 | -74.34 | 0.15 | air |  |
| 20 | 22.98 | 4 | 1.62299 / 58.1 | element 11 |
| 21 | 944.98 | 10.98 | air |  |
| 22 | 23.3 | 1 | 1.80518 / 25.4 | element 12 |
| 23 | 11.75 | 1.88 | air |  |
| 24 | 871.81 | 2.5 | 1.51633 / 64.1 | element 13 |
| 25 | -46.29 | 0.15 | air |  |
| 26 | 15.91 | 3.6 | 1.62299 / 58.1 | element 14 |
| 27 | infinity | 5 | air |  |
| 28 | infinity | 6 | 1.51633 / 64.1 |  |
| 29 | infinity | 5.510139 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.28 | mm | 0.0331 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
