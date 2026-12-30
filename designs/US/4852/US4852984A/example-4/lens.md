# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4852984A/example-4
- source: US4852984A
- example: Example 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 11 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field
of 15.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.85 | 9.95 | 1.60311 / 60.7 | element 1 |
| 2 | -481.46 | 0.19 | air |  |
| 3 | 69.84 | 8.71 | 1.6968 / 55.5 | element 2 |
| 4 | 183.45 | 0.19 | air |  |
| 5 | 57.27 | 11.19 | 1.744 / 44.8 | element 3 |
| 6 | 141.91 | 1.24 | air |  |
| 7 | 202.94 | 1.87 | 1.78472 / 25.7 | element 4 |
| 8 | 43.52 | 9.08 | air |  |
| 9 | 359.82 | 6.22 | 1.834 / 37.2 | element 5 |
| 10 | -124.35 | 1.87 | 1.6968 / 55.5 | element 6 |
| 11 | 303.48 | 3.73 | air |  |
| 12 | -215.52 | 1.87 | 1.6172 / 54 | element 7 |
| 13 | 51.69 | 24.25 | air |  |
| 14 | -45.96 | 2.49 | 1.78472 / 25.7 | element 8 |
| 15 | -621.79 | 7.46 | 1.7725 / 49.6 | element 9 |
| 16 | -62.39 | 0.25 | air |  |
| 17 | -443.75 | 5.19 | 1.7859 / 44.2 | element 10 |
| 18 | -79.47 | 0.25 | air |  |
| 19 | 71.66 | 6.95 | 1.6968 / 55.5 | element 11 |
| 20 | -554.43 | 47.730889 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
