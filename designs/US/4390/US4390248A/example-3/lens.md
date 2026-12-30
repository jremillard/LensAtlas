# Zoom lens, 15 elements, 36.2 to 83 mm, f/3.5

- lens: US4390248A/example-3
- source: US4390248A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 83
- f_number: 3.5
- half_field_deg: 30.85 to 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 36.2 to 83 mm at f/3.5, with a half field of 30.85
to 14.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | 30.85 | 1.125 | 15.907 | 6.4 | 56.36006 |
| 2 | 55 | 3.5 | not given | 11.686 | 5.462 | 6.284 | 56.356876 |
| 3 | 83 | 3.5 | 14.6 | 19.856 | 1.514 | 2.062 | 56.354307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 46.4 | 7.6 | 1.67 / 57.4 | element 2 |
| 3 | 147.55 | 0.1 | air |  |
| 4 | 68.074 | 3.29 | 1.6968 / 55.5 | element 3 |
| 5 | 125.906 | 0.1 | air |  |
| 6 | 48.462 | 6.62 | 1.6968 / 55.5 | element 4 |
| 7 | 176.447 | d7 | air |  |
| 8 | 190.154 | 1.6 | 1.83481 / 42.7 | element 5 |
| 9 | 23.537 | 1.71 | air |  |
| 10 | 41.016 | 1.5 | 1.804 / 46.6 | element 6 |
| 11 | 18.511 | 4.29 | air |  |
| 12 | -116.602 | 1.3 | 1.6968 / 55.5 | element 7 |
| 13 | 46.053 | 0.82 | air |  |
| 14 | 29.231 | 4.13 | 1.84666 / 23.9 | element 8 |
| 15 | -332.559 | d15 | air |  |
| 16 | -32.325 | 1.4 | 1.6968 / 55.5 | element 9 |
| 17 | -78.297 | d17 | air |  |
| 18 | 66.059 | 3.09 | 1.6968 / 55.5 | element 10 |
| 19 | -71.556 | 0.1 | air |  |
| 20 | 28.242 | 4.85 | 1.53358 / 51.6 | element 11 |
| 21 | -35.003 | 1.2 | 1.804 / 46.6 | element 12 |
| 22 | 3895.7 | 6.17 | air |  |
| 23 | -209.864 | 1.5 | 1.84666 / 23.9 | element 13 |
| 24 | 32.517 | 1.93 | air |  |
| 25 | -71.313 | 2.81 | 1.618 / 63.4 | element 14 |
| 26 | -26.887 | 0.16 | air |  |
| 27 | 41.407 | 3.44 | 1.618 / 63.4 | element 15 |
| 28 | -135.948 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 27 is printed as 441.407 and taken as 41.407. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: the text puts it in front of the relay lens (the space before surface 18), but does not
  print the distance.
