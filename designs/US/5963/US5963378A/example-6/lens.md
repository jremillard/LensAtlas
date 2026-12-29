# Zoom lens, 13 elements, 1 mm, f/1.65

- lens: US5963378A/example-6
- source: US5963378A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.65
- half_field_deg: 28.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 mm at f/1.65, with a half field of 28.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.434 | 0.2 | 1.84666 / 23.8 | element 1 |
| 2 | 5.187 | 0.83 | 1.603112 / 60.7 | element 2 |
| 3 | -33.724 | 0.03 | air |  |
| 4 | 4.111 | 0.47 | 1.721995 / 53.8 | element 3 |
| 5 | 7.644 | 0.15 | air |  |
| 6 | 5.489 | 0.1 | 1.882997 / 40.8 | element 4 |
| 7 | 1.156 | 0.52 | air |  |
| 8 | -2.623 | 0.1 | 1.882997 / 40.8 | element 5 |
| 9 | 7.551 | 0.12 | air |  |
| 10 | 3.512 | 0.42 | 1.84666 / 23.8 | element 6 |
| 11 | -3.829 | 0.04 | air |  |
| 12 | -3.023 | 0.1 | 1.772499 / 49.6 | element 7 |
| 13 | -5.204 | 4.67 | air |  |
| 14 | infinity | 0.33 | air | stop |
| 15 | 14.873 | 0.13 | 1.603112 / 60.7 | element 8 |
| 16 | 2.725 | 0.5 | air |  |
| 17 | 3.742 | 0.92 | 1.60342 / 38 | element 9 |
| 18 | -3.099 | 0.15 | 1.834807 / 42.7 | element 10 |
| 19 | -4.747 | 2.38 | air |  |
| 20 | 10.079 | 0.15 | 1.84666 | element 11 |
| 21 | 2.618 | 0.75 | 1.48749 / 70.2 | element 12 |
| 22 | -7.647 | 0.02 | air |  |
| 23 | 3.948 | 0.62 | 1.51633 / 64.2 | element 13 |
| 24 | -6.353 | 0.67 | air |  |
| 25 | infinity | 0.42 | 1.51633 / 64.2 |  |
| 26 | infinity | 4 | 1.60342 / 38 |  |
| 27 | infinity | 0.672698 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 13, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
