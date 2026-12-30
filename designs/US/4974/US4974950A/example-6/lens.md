# Telephoto lens, 9 elements, 300 mm, f/5.6

- lens: US4974950A/example-6
- source: US4974950A
- example: Example 6, in text.md
- type: telephoto lens
- elements: 9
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
has 9 elements with spherical surfaces only. The focal length is 300 mm at f/5.6, with a half field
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
| 1 | 99.479 | 3 | 1.72916 / 54.7 | element 1 |
| 2 | 284.343 | 0.09 | air |  |
| 3 | 80.594 | 5.73 | 1.65844 / 50.9 | element 2 |
| 4 | -261.667 | 0.55 | air |  |
| 5 | -256.555 | 2 | 1.72047 / 34.7 | element 3 |
| 6 | 91.048 | 81.43 | air |  |
| 7 | 153.938 | 1.99 | 1.755 / 52.3 | element 4 |
| 8 | 59.318 | 0.7 | air |  |
| 9 | 105.719 | 3 | 1.53256 / 45.9 | element 5 |
| 10 | -74.627 | 0.03 | air |  |
| 11 | -88.767 | 2 | 1.755 / 52.3 | element 6 |
| 12 | 145.415 | 15.74 | air |  |
| 13 | 77.361 | 3 | 1.757 / 47.8 | element 7 |
| 14 | 192.183 | 22.49 | air |  |
| 15 | -48.198 | 2 | 1.58267 / 46.4 | element 8 |
| 16 | -104.443 | 5.34 | air |  |
| 17 | 124.607 | 3 | 1.757 / 47.8 | element 9 |
| 18 | 1998.296 | 103.116091 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
