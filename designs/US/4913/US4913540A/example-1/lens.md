# Projection lens, 7 elements, 100 mm, f/7

- lens: US4913540A/example-1
- source: US4913540A
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 7
- half_field_deg: 26
- magnification: -0.057
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telecentric projection
lens system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/7,
with a half field of 26 degrees. It is used at a magnification of -0.057.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1753.321 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.972 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | -224.972 | 23.45 | air |  |
| 3 | -639.92 | 3.12 | 1.65844 / 50.9 | element 2 |
| 4 | 103.737 | 10.62 | air |  |
| 5 | -26.55 | 3.75 | 1.80518 / 25.4 | element 3 |
| 6 | -168.469 | 17.71 | 1.51633 / 64.1 | element 4 |
| 7 | -38.433 | 0.62 | air |  |
| 8 | -121.11 | 13.56 | 1.51633 / 64.1 | element 5 |
| 9 | -60.812 | 0.62 | air |  |
| 10 | -826.647 | 18.37 | 1.51633 / 64.1 | element 6 |
| 11 | -88.124 | 0.62 | air |  |
| 12 | 256.218 | 15.69 | 1.51633 / 64.1 | element 7 |
| 13 | -256.218 | 121.6782 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.057 but no object distance. The object distance and the
  last thickness are calculated from it.
