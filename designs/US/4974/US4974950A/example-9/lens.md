# Telephoto lens, 8 elements, 300 mm, f/5.6

- lens: US4974950A/example-9
- source: US4974950A
- example: Example 9, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 5.6
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaishi from the patent "Optical system for deflecting image". It
has 8 elements with spherical surfaces only. The focal length is 300 mm at f/5.6, with a half field
of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.125 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.018 | 2.94 | 1.72916 / 54.7 | element 1 |
| 2 | 241.595 | 0.03 | air |  |
| 3 | 98.919 | 5.39 | 1.65844 / 50.9 | element 2 |
| 4 | -185.588 | 0 | air |  |
| 5 | -191.57 | 1.93 | 1.72047 / 34.7 | element 3 |
| 6 | 117.945 | 83.85 | air |  |
| 7 | 222.203 | 1.55 | 1.53172 / 48.9 | element 4 |
| 8 | 90 | 2 | 1.53256 / 45.9 | element 5 |
| 9 | -94.513 | 0.33 | air |  |
| 10 | -119.241 | 2 | 1.755 / 52.3 | element 6 |
| 11 | 67.571 | 17.5 | air |  |
| 12 | -31.384 | 1.78 | 1.58267 / 46.4 | element 7 |
| 13 | -37.475 | 0.01 | air |  |
| 14 | 115.875 | 3.01 | 1.757 / 47.8 | element 8 |
| 15 | -591.888 | 135.48802 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
