# Camera lens, 9 elements, 300 mm, f/5.6

- lens: US4974950A/example-2
- source: US4974950A
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaishi from the patent "Optical system for deflecting image". It
has 9 elements with spherical surfaces only. The focal length is 300 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.73 | 5 | 1.6968 | element 1 |
| 2 | -321.53 | 0.54 | air |  |
| 3 | -219.65 | 3 | 1.5927 | element 2 |
| 4 | 300.5 | 0.12 | air |  |
| 5 | 78.43 | 4 | 1.6968 | element 3 |
| 6 | 137.83 | 101.07 | air |  |
| 7 | 460.33 | 2 | 1.755 | element 4 |
| 8 | 52.52 | 0.49 | air |  |
| 9 | 64.37 | 4 | 1.53256 | element 5 |
| 10 | -136.83 | 0.09 | air |  |
| 11 | -431.69 | 2 | 1.755 | element 6 |
| 12 | 125.79 | 6.17 | air |  |
| 13 | 54.81 | 3 | 1.589 | element 7 |
| 14 | 178.98 | 19.23 | air |  |
| 15 | -42.33 | 2 | 1.66892 | element 8 |
| 16 | -278.26 | 17.4 | air |  |
| 17 | 73.9 | 3 | 1.589 | element 9 |
| 18 | -1160.89 | 75.359244 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
