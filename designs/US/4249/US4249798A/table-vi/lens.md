# Zoom lens, 8 elements, 1 to 2.78 mm

- lens: US4249798A/table-vi
- source: US4249798A
- example: Table VI, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.78
- f_number: 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Vivitar Corporation from the patent "Miniature camera with zoom lens". It has 8
elements with spherical surfaces only. The focal length is 1 to 2.78 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | s9 | d11 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 5.6 | not given | 3.5 | 0.1 | 0.06 | 1.11 | 0.9517 |
| 2 | 1.74 | 5.6 | not given | 2.28 | 0.09 | 0.05 | 2.34 | 0.964883 |
| 3 | 2.78 | 5.6 | not given | 1.31 | 0.15 | 0.11 | 3.25 | 0.941681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.54 | 0.16 | 1.785 / 25.7 | element 1 |
| 2 | -4.04 | 0.01 | air |  |
| 3 | -5.56 | 0.09 | 1.673 / 56.5 | element 2 |
| 4 | 1.28 | d4 | air |  |
| 5 | 1.88 | 0.23 | 1.697 / 55.5 | element 3 |
| 6 | -8.06 | 0.01 | air |  |
| 7 | 0.98 | 0.19 | 1.697 / 55.5 | element 4 |
| 8 | -2.75 | 0.05 | 1.785 / 25.7 | element 5 |
| 9 | 8.89 | d9 | air |  |
| 10 | 14.46 | 0.05 | 1.558 / 44.3 | element 6 |
| 11 | 0.61 | d11 | air |  |
| 12 | 3.13 | 0.26 | 1.603 / 60.7 | element 7 |
| 13 | -1.66 | 0.02 | air |  |
| 14 | -1.42 | 0.09 | 1.785 / 25.7 | element 8 |
| 15 | -2.16 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | lens table of Table VI in text.md |
| f_2 | focal length | position 2 | 1.74 | mm | 0.00696 | printed | lens table of Table VI in text.md |
| f_3 | focal length | position 3 | 2.78 | mm | 0.0111 | printed | lens table of Table VI in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 0.04 in front of surface 10. s9 is calculated from this and d9.
- Misprint corrected: d4 of the middle position is printed as 2.20 and taken as 2.28. The first and
  the last lens group are fixed, so the three spaces add up to 4.71 in the other two positions. With
  2.28 this holds here too, and the focal length is 1.737 instead of 1.768.
- The patent prints the numbers with two decimals only, for a focal length of 1. It prints a back
  focus of 0.91; the table gives 0.94 to 0.96.
