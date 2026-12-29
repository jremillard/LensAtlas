# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4223982A/example-1
- source: US4223982A
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Semi-wide angle photographic
lens having short overall length". It has 6 elements with spherical surfaces only. The focal length
is 100 mm at f/2.8, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.91 | 3.26 | 1.72825 / 28.5 | element 1 |
| 2 | 42.26 | 1.59 | air |  |
| 3 | 43.9 | 9.18 | 1.762 / 40.2 | element 2 |
| 4 | -248.88 | 6.76 | air |  |
| 5 | -59.63 | 4.11 | 1.58913 / 61.1 | element 3 |
| 6 | 71.64 | 5.44 | air |  |
| 7 | -47.4 | 3.36 | 1.72825 / 28.5 | element 4 |
| 8 | 67.4 | 10.74 | 1.72 / 50.2 | element 5 |
| 9 | -45.18 | 0.41 | air |  |
| 10 | 399.8 | 6.15 | 1.762 / 40.2 | element 6 |
| 11 | -94.37 | 95.985828 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 95.967 | mm | 0.384 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
