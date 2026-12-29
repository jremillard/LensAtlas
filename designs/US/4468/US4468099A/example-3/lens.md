# Telephoto lens, 9 elements, 1000 mm, f/8

- lens: US4468099A/example-3
- source: US4468099A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 9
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

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 9 elements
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
| 1 | 2469.077 | 9.35 | 1.48749 / 70.1 | element 1 |
| 2 | -717.701 | 0.43 | air |  |
| 3 | 679.997 | 12.76 | 1.497 / 81.6 | element 2 |
| 4 | -311.611 | 20.87 | air |  |
| 5 | -254.711 | 5.43 | 1.7859 / 44.2 | element 3 |
| 6 | 1943.687 | 0.65 | air |  |
| 7 | 239.661 | 12.76 | 1.497 / 81.6 | element 4 |
| 8 | -844.727 | 220.2 | air |  |
| 9 | 71.265 | 5.1 | 1.58913 / 61 | element 5 |
| 10 | 63.894 | 33.53 | air |  |
| 11 | 152.013 | 3.4 | 1.7552 / 27.5 | element 6 |
| 12 | 312.569 | 2.55 | 1.713 / 53.8 | element 7 |
| 13 | 103.818 | 3.4 | air |  |
| 14 | 322.125 | 3.4 | 1.7552 / 27.5 | element 8 |
| 15 | -2738.831 | 2.55 | 1.713 / 53.8 | element 9 |
| 16 | 134.687 | 254.060143 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
