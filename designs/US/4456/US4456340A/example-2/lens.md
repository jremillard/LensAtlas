# Converter lens, 7 elements, -220.82 mm

- lens: US4456340A/example-2
- source: US4456340A
- example: Example 2, in text.md
- type: converter lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -220.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Canon Kabushiki Kaisha from the patent "Optical system for focal length
conversion". It has 7 elements with spherical surfaces only. The focal length is -220.82 mm.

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
| 1 | 79.875 | 8 | 1.48749 / 70.1 | element 1 |
| 2 | -73.755 | 4 | 1.883 / 40.8 | element 2 |
| 3 | 151.577 | 5.33 | air |  |
| 4 | 152.661 | 7 | 1.5927 / 35.3 | element 3 |
| 5 | -88.805 | 39.95 | air |  |
| 6 | 1121.172 | 4 | 1.5927 / 35.3 | element 4 |
| 7 | -579.803 | 2.5 | 1.804 / 46.6 | element 5 |
| 8 | 39.107 | 1.59 | air |  |
| 9 | 40.541 | 4.5 | 1.5927 / 35.3 | element 6 |
| 10 | -127.316 | 2 | 1.804 / 46.6 | element 7 |
| 11 | 120.177 | -165.416495 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -220.82 | mm | 0.883 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Behind the master lens (focal length 1160) the focal length grows 1.41 times. Distance between the
  principal points -26.91, principal point distance to the master lens 1094.28, space between the
  master lens and this lens 93.07.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
