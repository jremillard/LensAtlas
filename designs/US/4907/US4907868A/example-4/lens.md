# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4907868A/example-4
- source: US4907868A
- example: Example 4, in text.md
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
| 1 | 102.94 | 19.43 | 1.43387 / 95.1 | element 1 |
| 2 | -478.84 | 1.23 | air |  |
| 3 | 95.65 | 19.13 | 1.497 / 81.6 | element 2 |
| 4 | -261.16 | 0.07 | air |  |
| 5 | -259.44 | 5.63 | 1.7859 / 44.2 | element 3 |
| 6 | 315.96 | 0.51 | air |  |
| 7 | 57.52 | 6.14 | 1.60342 / 38 | element 4 |
| 8 | 46.9 | 40.32 | air |  |
| 9 | -265.67 | 6.14 | 1.80518 / 25.4 | element 5 |
| 10 | -74.81 | 2.56 | 1.6134 / 43.8 | element 6 |
| 11 | 85.57 | 29.12 | air |  |
| 12 | 615.62 | 5.83 | 1.5927 / 35.3 | element 7 |
| 13 | -57.12 | 1.84 | 1.804 / 46.6 | element 8 |
| 14 | 199.96 | 6.73 | air |  |
| 15 | 197.19 | 4.3 | 1.497 / 81.6 | element 9 |
| 16 | -125.85 | 2.79 | air |  |
| 17 | -45.39 | 1.53 | 1.6398 / 34.5 | element 10 |
| 18 | -1058.69 | 13.53 | air |  |
| 19 | -163.69 | 5.11 | 1.6935 / 53.2 | element 11 |
| 20 | -51.78 | 0.1 | air |  |
| 21 | 205.04 | 4.09 | 1.618 / 63.4 | element 12 |
| 22 | -313.2 | 120.150229 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
