# Zoom lens, 13 elements, 14.3 mm, f/1.6

- lens: US4490017A/example-3
- source: US4490017A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.3
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High-speed zoom lens". It has 13
elements with spherical surfaces only. The focal length is 14.3 mm at f/1.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.86 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 56.7 | 7.62 | 1.60311 / 60.7 | element 2 |
| 3 | -387.38 | 0.1 | air |  |
| 4 | 51.387 | 5.87 | 1.713 / 53.8 | element 3 |
| 5 | 212.5 | 0.93 | air |  |
| 6 | 325.5 | 1.2 | 1.691 / 54.8 | element 4 |
| 7 | 18.982 | 4.67 | air |  |
| 8 | -38.33 | 1.2 | 1.7725 / 49.7 | element 5 |
| 9 | 28.608 | 1.45 | air |  |
| 10 | 31.61 | 3.43 | 1.80518 / 25.4 | element 6 |
| 11 | -271.441 | 41.03 | air |  |
| 12 | -37.63 | 1.2 | 1.48749 / 70.1 | element 7 |
| 13 | 472 | 1.42 | air |  |
| 14 | 106.775 | 4.16 | 1.67 / 57.3 | element 8 |
| 15 | -36.54 | 5.07 | air |  |
| 16 | 48.35 | 2.88 | 1.62041 / 60.3 | element 9 |
| 17 | 2100 | 0.1 | air |  |
| 18 | 19.75 | 5.48 | 1.62041 / 60.3 | element 10 |
| 19 | 640 | 1.76 | air |  |
| 20 | -109.125 | 1.2 | 1.80518 / 25.4 | element 11 |
| 21 | 30.5 | 15 | air |  |
| 22 | 22.199 | 1.6 | 1.80518 / 25.4 | element 12 |
| 23 | 12.059 | 4.84 | air |  |
| 24 | 17.608 | 5.06 | 1.713 / 53.8 | element 13 |
| 25 | -81.262 | 13.902987 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3 | mm | 0.0572 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- This is the shortest focal length of a zoom lens that goes to 84. The patent prints the spaces for
  this setting only.
