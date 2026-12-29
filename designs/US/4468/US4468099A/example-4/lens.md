# Telephoto lens, 11 elements, 1000 mm, f/8

- lens: US4468099A/example-4
- source: US4468099A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 8
- half_field_deg: 1.24
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 11 elements
with spherical surfaces only. The focal length is 1000 mm at f/8, with a half field of 1.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.94 | 1.48749 / 70.1 | element 1 |
| 2 | -519.688 | 1.12 | air |  |
| 3 | 811.016 | 21.57 | 1.497 / 81.6 | element 2 |
| 4 | -398.26 | 13 | air |  |
| 5 | -353.862 | 9.49 | 1.7859 / 44.2 | element 3 |
| 6 | 1949.199 | 5.69 | air |  |
| 7 | 260.94 | 19.41 | 1.497 / 81.6 | element 4 |
| 8 | 1790.102 | 248.53 | air |  |
| 9 | 106.726 | 8.74 | 1.51118 / 51 | element 5 |
| 10 | 465.894 | 3.4 | air |  |
| 11 | 268.955 | 3.97 | 1.816 / 46.6 | element 6 |
| 12 | 72.264 | 8.77 | 1.50137 / 56.4 | element 7 |
| 13 | 194.506 | 14.74 | air |  |
| 14 | 204.238 | 3.28 | 1.6134 / 43.8 | element 8 |
| 15 | 75.801 | 6.63 | 1.5927 / 35.3 | element 9 |
| 16 | 178.096 | 29.51 | air |  |
| 17 | 279.654 | 4.17 | 1.74 / 28.3 | element 10 |
| 18 | -1790.102 | 3.02 | 1.713 / 53.8 | element 11 |
| 19 | 120.436 | 275.147198 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
