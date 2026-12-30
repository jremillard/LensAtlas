# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4844602A/example-3
- source: US4844602A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2.8
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system for deflecting image". It
has 12 elements with spherical surfaces only. The focal length is 300 mm at f/2.8, with a half field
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
| 1 | 130.31 | 15.76 | 1.43387 / 95.1 | element 1 |
| 2 | -493.45 | 0.7 | air |  |
| 3 | 119.76 | 18.54 | 1.497 / 81.6 | element 2 |
| 4 | -453.33 | 3.54 | air |  |
| 5 | -334.06 | 5.64 | 1.72047 / 34.7 | element 3 |
| 6 | 306.37 | 31.83 | air |  |
| 7 | 48.27 | 6.2 | 1.58913 / 61 | element 4 |
| 8 | 42.32 | 17.37 | air |  |
| 9 | -223.26 | 6.1 | 1.80518 / 25.4 | element 5 |
| 10 | -77.02 | 2.54 | 1.6134 / 43.8 | element 6 |
| 11 | 93.78 | 35.8 | air |  |
| 12 | 618.33 | 5.08 | 1.8061 / 40.9 | element 7 |
| 13 | -81.1 | 3.05 | 1.60311 / 60.7 | element 8 |
| 14 | 83.07 | 11.34 | air |  |
| 15 | infinity | 2.03 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.1 | 1.4059 / 52 |  |
| 17 | infinity | 2.03 | 1.51633 / 64.1 |  |
| 18 | infinity | 2.03 | air |  |
| 19 | 133.15 | 3.29 | 1.72 / 50.2 | element 9 |
| 20 | 248.23 | 3.34 | air |  |
| 21 | -528.04 | 2.91 | 1.8061 / 40.9 | element 10 |
| 22 | -1399.05 | 0.11 | air |  |
| 23 | 91.88 | 7.92 | 1.57135 / 53 | element 11 |
| 24 | -79.67 | 2.58 | 1.80518 / 25.4 | element 12 |
| 25 | -237.78 | 2.03 | air |  |
| 26 | infinity | 2.03 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.1 | 1.4059 / 52 |  |
| 28 | infinity | 2.03 | 1.51633 / 64.1 |  |
| 29 | infinity | 110.534073 | air | to the image |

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
