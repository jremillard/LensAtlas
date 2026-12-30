# Camera lens, 9 elements, 300 mm, f/5.6

- lens: US4974950A/example-3
- source: US4974950A
- example: Example 3, in text.md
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
| 1 | 104.54 | 6 | 1.67 / 57.4 | element 1 |
| 2 | -1706 | 0.79 | air |  |
| 3 | -359.39 | 6 | 1.67 / 57.4 | element 2 |
| 4 | -141.69 | 0 | air |  |
| 5 | -141.69 | 4 | 1.5927 / 35.3 | element 3 |
| 6 | 319.72 | 93.74 | air |  |
| 7 | 74.74 | 4 | 1.5927 / 35.3 | element 4 |
| 8 | -84.04 | 1.02 | air |  |
| 9 | -78.63 | 2.7 | 1.883 / 40.8 | element 5 |
| 10 | -117.15 | 0.03 | air |  |
| 11 | -230.86 | 2.7 | 1.883 / 40.8 | element 6 |
| 12 | 76.77 | 47.45 | air |  |
| 13 | -74.53 | 2.5 | 1.5927 / 35.3 | element 7 |
| 14 | 47.74 | 1.06 | air |  |
| 15 | 56.19 | 3.5 | 1.883 / 40.8 | element 8 |
| 16 | -207.17 | 0.09 | air |  |
| 17 | 85.55 | 3 | 1.883 / 40.8 | element 9 |
| 18 | 115.07 | 129.559289 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
