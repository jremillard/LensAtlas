# Telephoto lens, 8 elements, 100 mm, f/2.9

- lens: US4545654A/example-4
- source: US4545654A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 3.14
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright telephoto lens". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field
of 3.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.669 | 3.59 | 1.62004 / 36.3 | element 1 |
| 2 | -221.024 | 0.279 | air |  |
| 3 | 36.366 | 4.798 | 1.43387 / 95.2 | element 2 |
| 4 | 742.199 | 0.478 | air |  |
| 5 | 65.203 | 3.569 | 1.497 / 81.6 | element 3 |
| 6 | -296.475 | 0.449 | air |  |
| 7 | -248.696 | 3.085 | 1.80518 / 25.4 | element 4 |
| 8 | 65.468 | 10.7 | air |  |
| 9 | -70.963 | 2.588 | 1.7495 / 35.3 | element 5 |
| 10 | 65.907 | 5.163 | air |  |
| 11 | 132.934 | 3.097 | 1.80518 / 25.4 | element 6 |
| 12 | -55.244 | 0.513 | air |  |
| 13 | 306.877 | 2.052 | 1.6727 / 32.1 | element 7 |
| 14 | 72.011 | 18.461 | air |  |
| 15 | 11.824 | 1.862 | 1.8061 / 40.9 | element 8 |
| 16 | 10.145 | 30.138455 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 30.142 | mm | 0.121 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The back focus is the printed overall length 90.826 less the sum of the thicknesses, 60.684.
