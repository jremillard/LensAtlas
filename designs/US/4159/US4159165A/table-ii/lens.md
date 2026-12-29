# Zoom lens, 9 elements, 24.5 to 47 mm, f/3.65

- lens: US4159165A/table-ii
- source: US4159165A
- example: Table II, in text.md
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
| 1 | 24.5 | 3.65 | not given | 26.357 | 40.058576 |
| 2 | 47 | 3.65 | not given | 0.01 | 59.822958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.741 | 4.311 | 1.621 / 62.4 | element 1 |
| 2 | 423.928 | 0.1 | air |  |
| 3 | 74.864 | 3.444 | 1.804 / 46.5 | element 2 |
| 4 | 20.421 | 8.562 | air |  |
| 5 | 351.059 | 2.5 | 1.627 / 59.1 | element 3 |
| 6 | 26.808 | 5.218 | air |  |
| 7 | 29.438 | 4 | 1.762 / 28.6 | element 4 |
| 8 | 66.197 | d8 | air |  |
| 9 | 51.01 | 15.146 | 1.599 / 39.8 | element 5 |
| 10 | -19.747 | 2.1 | 1.79 / 25.5 | element 6 |
| 11 | -41.271 | 2 | air |  |
| 12 | 18.823 | 3.5 | 1.603 / 37.7 | element 7 |
| 13 | 123.648 | 1.062 | air |  |
| 14 | -105.973 | 5.319 | 1.798 / 25.5 | element 8 |
| 15 | 19.915 | 2.213 | air |  |
| 16 | -482.108 | 2.193 | 1.844 / 45.6 | element 9 |
| 17 | -30.111 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Table II in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | lens table of Table II in text.md |
| f_2 | focal length | position 2 | 47 | mm | 0.5 | printed | lens table of Table II in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.8 | mm | 0.239 | printed | lens table of Table II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
