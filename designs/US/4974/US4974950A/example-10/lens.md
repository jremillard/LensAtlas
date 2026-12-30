# Telephoto lens, 10 elements, 300 mm, f/5.6

- lens: US4974950A/example-10
- source: US4974950A
- example: Example 10, in text.md
- type: telephoto lens
- elements: 10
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
has 10 elements with spherical surfaces only. The focal length is 300 mm at f/5.6, with a half field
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
| 1 | 104.362 | 3.28 | 1.72916 / 54.7 | element 1 |
| 2 | 237.219 | 0.06 | air |  |
| 3 | 81.13 | 5.86 | 1.65844 / 50.9 | element 2 |
| 4 | -224.294 | 0.17 | air |  |
| 5 | -226.267 | 1.98 | 1.72047 / 34.7 | element 3 |
| 6 | 104.506 | 81.81 | air |  |
| 7 | 118.608 | 1.98 | 1.755 / 52.3 | element 4 |
| 8 | 59.823 | 1.34 | air |  |
| 9 | 634.826 | 2.99 | 1.53256 / 45.9 | element 5 |
| 10 | -78.033 | 1.54 | air |  |
| 11 | -84.901 | 2 | 1.755 / 52.3 | element 6 |
| 12 | 396.208 | 25.32 | air |  |
| 13 | 72.492 | 3 | 1.757 / 47.8 | element 7 |
| 14 | -500 | 1.98 | 1.755 / 52.3 | element 8 |
| 15 | 192.068 | 20.09 | air |  |
| 16 | -48.235 | 1.99 | 1.58267 / 46.4 | element 9 |
| 17 | -201.397 | 0.09 | air |  |
| 18 | 135.6 | 2.99 | 1.757 / 47.8 | element 10 |
| 19 | -390.113 | 101.440451 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
