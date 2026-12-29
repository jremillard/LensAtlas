# Telephoto lens, 10 elements, 1000 mm, f/8

- lens: US4468099A/example-2
- source: US4468099A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 10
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

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 10 elements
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
| 1 | infinity | 6.8 | 1.51633 / 64.1 | element 1 |
| 2 | -599.196 | 0.85 | air |  |
| 3 | 644.179 | 14.46 | 1.497 / 81.6 | element 2 |
| 4 | -293.495 | 20.49 | air |  |
| 5 | -241.622 | 5.43 | 1.7859 / 44.2 | element 3 |
| 6 | 1937.929 | 0.44 | air |  |
| 7 | 239.196 | 14.46 | 1.497 / 81.6 | element 4 |
| 8 | -803.059 | 209.98 | air |  |
| 9 | 106.229 | 6.8 | 1.58144 / 40.7 | element 5 |
| 10 | 344.279 | 0.82 | air |  |
| 11 | 268.06 | 2.55 | 1.883 / 40.8 | element 6 |
| 12 | 106.946 | 32.68 | air |  |
| 13 | 90.794 | 3.4 | 1.7552 / 27.5 | element 7 |
| 14 | 132.467 | 2.55 | 1.713 / 53.8 | element 8 |
| 15 | 71.492 | 8.54 | air |  |
| 16 | 325.624 | 3.4 | 1.7552 / 27.5 | element 9 |
| 17 | -2510.332 | 2.55 | 1.713 / 53.8 | element 10 |
| 18 | 135.31 | 254.145623 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
