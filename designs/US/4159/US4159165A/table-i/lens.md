# Zoom lens, 9 elements, 24.5 to 47 mm, f/3.65

- lens: US4159165A/table-i
- source: US4159165A
- example: Table I, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.5 to 47
- f_number: 3.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 24.5 to 47 mm at f/3.65. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 |
|---|---|---|---|---|---|
| 1 | 24.5 | 3.65 | not given | 25.302 | 40.086843 |
| 2 | 47 | 3.65 | not given | 0.63 | 60.218683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.914 | 4.311 | 1.723 / 38 | element 1 |
| 2 | 5555.863 | 0.1 | air |  |
| 3 | 81.344 | 3.494 | 1.743 / 49.2 | element 2 |
| 4 | 19.449 | 9.955 | air |  |
| 5 | 243.412 | 2.5 | 1.62 / 60.3 | element 3 |
| 6 | 28.774 | 3.383 | air |  |
| 7 | 28.163 | 4 | 1.757 / 31.8 | element 4 |
| 8 | 59.412 | d8 | air |  |
| 9 | 45.909 | 11.122 | 1.582 / 42 | element 5 |
| 10 | -19.127 | 2.1 | 1.785 / 25.7 | element 6 |
| 11 | -45.507 | 2 | air |  |
| 12 | 19.705 | 3.5 | 1.593 / 35.5 | element 7 |
| 13 | 144.587 | 1.814 | air |  |
| 14 | -226.943 | 4.305 | 1.785 / 26.9 | element 8 |
| 15 | 19.181 | 2.922 | air |  |
| 16 | 158.438 | 2.193 | 1.804 / 46.5 | element 9 |
| 17 | -35.46 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Table I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | lens table of Table I in text.md |
| f_2 | focal length | position 2 | 47 | mm | 0.5 | printed | lens table of Table I in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.1 | mm | 0.24 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
