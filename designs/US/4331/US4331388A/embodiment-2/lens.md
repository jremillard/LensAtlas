# Zoom lens, 8 elements, 235.3 mm, f/11

- lens: US4331388A/embodiment-2
- source: US4331388A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 235.3
- f_number: 11
- half_field_deg: 10
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Xerox Corporation from the patent "Gas zoom lens". It has 8 elements with spherical
surfaces only. The focal length is 235.3 mm at f/11, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 377.813 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.328 | 8.4 | 1.651 / 55.8 | element 1 |
| 2 | 78.6647 | 31.8409 | air |  |
| 3 | 68.7752 | 11.28 | 1.651 / 55.8 | element 2 |
| 4 | -147.852 | 7.2 | 1.526 / 51 | element 3 |
| 5 | 385.7787 | 0.5 | air |  |
| 6 | 35.0314 | 6.48 | 1.633 / 57.7 | element 4 |
| 7 | 30.6058 | 25.941 | air |  |
| 8 | -70.4804 | 6.48 | 1.746 / 27.9 | element 5 |
| 9 | 1518.4936 | 4.4984 | air |  |
| 10 | -4192.0727 | 7.2 | 1.591 / 39.7 | element 6 |
| 11 | -25.5272 | 11.68 | 1.645 / 37 | element 7 |
| 12 | -67.6515 | 0.5 | air |  |
| 13 | -2415.7485 | 8.4 | 1.651 / 55.8 | element 8 |
| 14 | -294.0486 | 451.621 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 235.3 | mm | 0.941 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -1, like the distance of the image.
