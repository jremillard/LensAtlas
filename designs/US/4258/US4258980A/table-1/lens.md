# Camera lens, 8 elements, 1 mm, f/2

- lens: US4258980A/table-1
- source: US4258980A
- example: Table 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Vivitar Corporation from the patent "Retrofocus lens". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/2, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.752 | 0.167 | 1.697 / 55.5 | element 1 |
| 2 | 10.49 | 0.008 | air |  |
| 3 | 1.421 | 0.082 | 1.697 / 55.5 | element 2 |
| 4 | 0.53 | 0.387 | air |  |
| 5 | 1.34 | 0.061 | 1.603 / 60.7 | element 3 |
| 6 | 0.58 | 0.176 | air |  |
| 7 | 1.032 | 0.245 | 1.717 / 29.5 | element 4 |
| 8 | -9.947 | 0.155 | air |  |
| 9 | infinity | 0.221 | 1.603 / 60.7 | element 5 |
| 10 | -0.799 | 0.101 | air |  |
| 11 | -0.78 | 0.074 | 1.805 / 25.5 | element 6 |
| 12 | 2.379 | 0.069 | air |  |
| 13 | -2.431 | 0.169 | 1.64 / 60.2 | element 7 |
| 14 | -0.741 | 0.008 | air |  |
| 15 | 4.377 | 0.161 | 1.64 / 60.2 | element 8 |
| 16 | -1.385 | 1.596899 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.59 | mm | 0.00636 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.5969). The
  patent means something else, or the number was misread.
- The patent calls the focal length used here "Fo".
