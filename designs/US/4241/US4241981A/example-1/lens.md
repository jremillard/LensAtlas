# Zoom lens, 10 elements, 24.7 to 48.5 mm

- lens: US4241981A/example-1
- source: US4241981A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact wide angle zoom lens".
It has 10 elements with spherical surfaces only. The focal length is 24.7 to 48.5 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 |
|---|---|---|---|---|---|
| 1 | 24.7 | not given | not given | 21.51 | 38.60981 |
| 2 | 48.5 | not given | not given | 1.06 | 61.042435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.684 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 43.521 | 3.22 | air |  |
| 3 | 90.739 | 7.3 | 1.62004 / 36.3 | element 2 |
| 4 | -99.547 | 0.1 | air |  |
| 5 | 45.49 | 1.4 | 1.883 / 40.8 | element 3 |
| 6 | 18.175 | 5.93 | air |  |
| 7 | -1067.75 | 1.5 | 1.64 / 60.1 | element 4 |
| 8 | 28.948 | 2.66 | air |  |
| 9 | 26.732 | 3.91 | 1.69895 / 30.1 | element 5 |
| 10 | 221.127 | d10 | air |  |
| 11 | 46.089 | 2.46 | 1.67 / 57.4 | element 6 |
| 12 | -162.341 | 2.4 | air |  |
| 13 | 27.215 | 1.78 | 1.6825 / 44.7 | element 7 |
| 14 | 39.045 | 0.1 | air |  |
| 15 | 20.554 | 8.28 | 1.59551 / 39.2 | element 8 |
| 16 | -23.131 | 0 | air |  |
| 17 | -23.131 | 2.51 | 1.84666 / 23.9 | element 9 |
| 18 | 17.116 | 2.3 | air |  |
| 19 | -193.791 | 2.29 | 1.71736 / 29.5 | element 10 |
| 20 | -22.084 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 9 is printed as -26.732 and taken as 26.732. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
