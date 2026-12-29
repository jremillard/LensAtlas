# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4223982A/example-3
- source: US4223982A
- example: Example 3, in text.md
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
| 1 | 73.13 | 3.44 | 1.72825 / 28.5 | element 1 |
| 2 | 40.94 | 1.69 | air |  |
| 3 | 43.15 | 9.54 | 1.72342 / 38 | element 2 |
| 4 | -200.63 | 6.91 | air |  |
| 5 | -61.94 | 4.85 | 1.58913 / 61.1 | element 3 |
| 6 | 84.07 | 5.49 | air |  |
| 7 | -44.49 | 4.76 | 1.72825 / 28.5 | element 4 |
| 8 | 60.51 | 11.6 | 1.6935 / 50.8 | element 5 |
| 9 | -43.72 | 0.4 | air |  |
| 10 | 241.43 | 6.43 | 1.72342 / 38 | element 6 |
| 11 | -102.08 | 98.973404 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 98.98 | mm | 0.396 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
