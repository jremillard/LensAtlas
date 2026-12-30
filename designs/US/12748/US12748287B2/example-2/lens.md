# Camera lens, 6 elements, 11.68 mm, f/2.88

- lens: US12748287B2/example-2
- source: US12748287B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.68
- f_number: 2.88
- half_field_deg: 41.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 6 elements with spherical surfaces only. The focal length is 11.68 mm at f/2.88, with a half
field of 41.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.52 | 0.9 | 1.53504 / 55.7 | element 1 |
| 2 | 30.268 | 0.59 | air |  |
| 3 | 5.062 | 0.8 | 1.5665 / 37.6 | element 2 |
| 4 | 8.515 | 3.14 | air |  |
| 5 | infinity | 1.67 | air |  |
| 6 | infinity | 1.44 | air |  |
| 7 | 11.016 | 2.59 | 1.53504 / 55.7 | element 3 |
| 8 | -21.069 | 2.64 | air |  |
| 9 | -3.021 | 0.9 | 1.6707 / 19.3 | element 4 |
| 10 | -5.202 | 0.25 | air |  |
| 11 | 88.777 | 2.86 | 1.53504 / 55.7 | element 5 |
| 12 | -7.238 | 0.3 | air |  |
| 13 | 3.574 | 1.5 | 1.53504 / 55.7 | element 6 |
| 14 | 3.13 | 5.9 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.68 | mm | 0.0467 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.56 | mm | 0.0302 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
