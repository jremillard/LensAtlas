# Telephoto lens, 11 elements, 1000 mm, f/8

- lens: US4468099A/example-6
- source: US4468099A
- example: Example 6, in text.md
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
| 1 | infinity | 10.17 | 1.51633 / 64.1 | element 1 |
| 2 | -539.608 | 0.85 | air |  |
| 3 | 739.446 | 13.55 | 1.497 / 81.6 | element 2 |
| 4 | -296.322 | 17.17 | air |  |
| 5 | -244.099 | 7.2 | 1.7859 / 44.2 | element 3 |
| 6 | 1835.354 | 0.8 | air |  |
| 7 | 230.501 | 13.55 | 1.497 / 81.6 | element 4 |
| 8 | -865.932 | 195.83 | air |  |
| 9 | 66.444 | 6.27 | 1.51118 / 51 | element 5 |
| 10 | 250.644 | 1.57 | air |  |
| 11 | 190.853 | 3.39 | 1.7725 / 49.6 | element 6 |
| 12 | 48.203 | 6.35 | 1.51454 / 54.7 | element 7 |
| 13 | 81.976 | 26.74 | air |  |
| 14 | 103.117 | 4.02 | 1.76182 / 26.5 | element 8 |
| 15 | 144.59 | 2.61 | 1.734 / 51.5 | element 9 |
| 16 | 88.487 | 16.89 | air |  |
| 17 | 283.685 | 3.39 | 1.76182 / 26.5 | element 10 |
| 18 | -1192.869 | 2.28 | 1.734 / 51.5 | element 11 |
| 19 | 115.612 | 259.134835 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
