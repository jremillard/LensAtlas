# Camera lens, 6 elements, 5.68 mm, f/2.83

- lens: US5682269A/example-2
- source: US5682269A
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 2.83
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Objective lens device". It has 6 elements
with spherical surfaces only. The focal length is 5.68 mm at f/2.83, with a half field of 22.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.52 | 1 | 1.60311 / 60.7 | element 1 |
| 2 | 3 | 2.45 | air |  |
| 3 | -27.67 | 1.5 | 1.6968 / 55.5 | element 2 |
| 4 | -5.48 | 1 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -17.96 | 2 | 1.6968 / 55.5 | element 3 |
| 7 | -6.64 | 1.49 | air |  |
| 8 | 6.57 | 1.5 | 1.84666 / 23.8 | element 4 |
| 9 | 4.44 | 0.58 | air |  |
| 10 | 20.92 | 0.5 | 1.84666 / 23.8 | element 5 |
| 11 | 4.55 | 3 | 1.7725 / 49.6 | element 6 |
| 12 | -9.07 | 1 | air |  |
| 13 | infinity | 4.5 | 1.51633 / 64.2 |  |
| 14 | infinity | 1.307616 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
