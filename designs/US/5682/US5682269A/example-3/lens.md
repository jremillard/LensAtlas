# Camera lens, 6 elements, 6 mm, f/2.83

- lens: US5682269A/example-3
- source: US5682269A
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.83
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Objective lens device". It has 6 elements
with spherical surfaces only. The focal length is 6 mm at f/2.83, with a half field of 21.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.74 | 1 | 1.60311 / 60.7 | element 1 |
| 2 | 2.93 | 1.99 | air |  |
| 3 | -21.25 | 0.8 | 1.6968 / 55.5 | element 2 |
| 4 | -6.08 | 1 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -8.13 | 2 | 1.6968 / 55.5 | element 3 |
| 7 | -5.18 | 1.48 | air |  |
| 8 | 20.64 | 1.5 | 1.84666 / 23.8 | element 4 |
| 9 | 5.23 | 0.5 | air |  |
| 10 | 7.09 | 0.5 | 1.84666 / 23.8 | element 5 |
| 11 | 5.53 | 3 | 1.7725 / 49.6 | element 6 |
| 12 | -8.36 | 1 | air |  |
| 13 | infinity | 4.5 | 1.51633 / 64.2 |  |
| 14 | infinity | 2.92734 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
