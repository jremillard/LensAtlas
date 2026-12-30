# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4907868A/example-5
- source: US4907868A
- example: Example 5, in text.md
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
| 1 | 97.88 | 19.44 | 1.43387 / 95.1 | element 1 |
| 2 | -630.88 | 1.23 | air |  |
| 3 | 94.95 | 19.13 | 1.497 / 81.6 | element 2 |
| 4 | -318.56 | 1.14 | air |  |
| 5 | -284.75 | 5.63 | 1.7859 / 44.2 | element 3 |
| 6 | 305.84 | 0.51 | air |  |
| 7 | 52.82 | 6.14 | 1.60342 / 38 | element 4 |
| 8 | 42.62 | 39.76 | air |  |
| 9 | -353.43 | 6.14 | 1.80518 / 25.4 | element 5 |
| 10 | -94.16 | 2.56 | 1.6134 / 43.8 | element 6 |
| 11 | 80.7 | 30 | air |  |
| 12 | 1142.13 | 5.83 | 1.5927 / 35.3 | element 7 |
| 13 | -52.75 | 0.02 | air |  |
| 14 | -54.94 | 2.05 | 1.7725 / 49.6 | element 8 |
| 15 | 188.55 | 6.74 | air |  |
| 16 | 149.91 | 4.09 | 1.497 / 81.6 | element 9 |
| 17 | -147.38 | 2.52 | air |  |
| 18 | -49.73 | 1.53 | 1.72047 / 34.7 | element 10 |
| 19 | -2047.48 | 14.64 | air |  |
| 20 | -166.11 | 5.11 | 1.6968 / 55.5 | element 11 |
| 21 | -53.67 | 0.1 | air |  |
| 22 | 174.48 | 4.09 | 1.618 / 63.4 | element 12 |
| 23 | -292.28 | 120.025527 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
