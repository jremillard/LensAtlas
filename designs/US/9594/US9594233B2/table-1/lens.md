# Zoom lens, 5 elements, 21.92 to 24.064 mm, f/2.413 to 2.526

- lens: US9594233B2/table-1
- source: US9594233B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.92 to 24.064
- f_number: 2.413 to 2.526
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Coretronic Corporation from the patent "Zoom lens". It has 5 elements. The focal
length is 21.92 to 24.064 mm at f/2.413 to 2.526. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d10 |
|---|---|---|---|---|
| 1 | 21.92 | 2.413 | 38.793 | 21.71144 |
| 2 | 24.064 | 2.526 | 33.214 | 22.9179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1168 | 1.73 | 1.516 / 64.14 | element 1 |
| 2 | 24.9 | d2 | air |  |
| 3 | 50.1 | 5.99 | 1.603 / 60.64 | element 2 |
| 4 | -50.1 | 0.92 | air |  |
| 5 | 17.7 | 10.18 | 1.667 / 48.33 | element 3 |
| 6 | 92.5 | 1.13 | air |  |
| 7 | -40.9 | 2.95 | 1.785 / 25.68 | element 4 |
| 8 | 14.6 | 1.14 | air |  |
| 9 | 99.2 | 5.7 | 1.639 / 55.38 | element 5 |
| 10 | -17.7 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.92 | mm | 0.0877 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.064 | mm | 0.0963 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 20.042, 21.358 for the last distance. The rays do not meet there at every
  position, so the paraxial focus is used here. The printed distance may be one of a cover glass, of
  one position only or of another focus setting.
