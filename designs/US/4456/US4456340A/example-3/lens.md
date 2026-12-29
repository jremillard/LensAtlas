# Converter lens, 6 elements, -211.34 mm

- lens: US4456340A/example-3
- source: US4456340A
- example: Example 3, in text.md
- type: converter lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -211.34
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Canon Kabushiki Kaisha from the patent "Optical system for focal length
conversion". It has 6 elements with spherical surfaces only. The focal length is -211.34 mm.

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
| 1 | 79.113 | 8.5 | 1.48749 / 70.1 | element 1 |
| 2 | -77.608 | 2.95 | 1.883 / 40.8 | element 2 |
| 3 | 150.351 | 6.61 | air |  |
| 4 | 164.209 | 6.23 | 1.5927 / 35.3 | element 3 |
| 5 | -92.557 | 41.28 | air |  |
| 6 | -2002.705 | 1.71 | 1.804 / 46.6 | element 4 |
| 7 | 38.252 | 7 | 1.5927 / 35.3 | element 5 |
| 8 | -79.906 | 1 | air |  |
| 9 | -86.621 | 1.7 | 1.7859 / 44.2 | element 6 |
| 10 | 129.063 | -158.592797 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -211.34 | mm | 0.845 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Behind the master lens (focal length 1160) the focal length grows 1.41 times. Distance between the
  principal points -25.88, principal point distance to the master lens 1096.94, space between the
  master lens and this lens 101.3.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
