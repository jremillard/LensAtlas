# Converter lens, 7 elements, -204.04 mm

- lens: US4456340A/example-1
- source: US4456340A
- example: Example 1, in text.md
- type: converter lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -204.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Canon Kabushiki Kaisha from the patent "Optical system for focal length
conversion". It has 7 elements with spherical surfaces only. The focal length is -204.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.621 | 8.47 | 1.48749 / 70.1 | element 1 |
| 2 | -75.621 | 2.69 | 1.883 / 40.8 | element 2 |
| 3 | 151.077 | 7.55 | air |  |
| 4 | 198.598 | 6.08 | 1.5927 / 35.3 | element 3 |
| 5 | -86.991 | 41.13 | air |  |
| 6 | -353.091 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | 44.061 | 6.32 | 1.5927 / 35.3 | element 5 |
| 8 | -76.101 | 1.99 | air |  |
| 9 | -82.307 | 2 | 1.7725 / 49.6 | element 6 |
| 10 | 59.973 | 4 | 1.48749 / 70.1 | element 7 |
| 11 | 372.075 | -154.987526 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -204.04 | mm | 0.816 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Behind the master lens (focal length 1160) the focal length grows 1.41 times. Distance between the
  principal points -25, principal point distance to the master lens 1099.08, space between the
  master lens and this lens 102.8.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
