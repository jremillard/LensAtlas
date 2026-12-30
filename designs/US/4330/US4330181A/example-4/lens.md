# Zoom lens, 13 elements, 51.92 to 194.16 mm, f/4.1 to 4.6

- lens: US4330181A/example-4
- source: US4330181A
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 51.92 to 194.16
- f_number: 4.1 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 13
elements with spherical surfaces only. The focal length is 51.92 to 194.16 mm at f/4.1 to 4.6. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d24 |
|---|---|---|---|---|---|---|
| 1 | 51.92 | 4.1 | not given | 4.26 | 35.03 | 38.011051 |
| 2 | 74.68 | not given | not given | 19.92 | 25.25 | 46.418868 |
| 3 | 128.04 | not given | not given | 35.67 | 12.05 | 65.351827 |
| 4 | 194.16 | 4.6 | not given | 46.26 | 3.2 | 84.49855 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1424.543 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 91.344 | 3.23 | air |  |
| 3 | 108.199 | 6.6 | 1.48749 / 70.1 | element 2 |
| 4 | -130.636 | 0.1 | air |  |
| 5 | 114.625 | 4.9 | 1.48749 / 70.1 | element 3 |
| 6 | -198.474 | d6 | air |  |
| 7 | -191.827 | 1.4 | 1.7725 / 49.6 | element 4 |
| 8 | 106.316 | 4.36 | air |  |
| 9 | -49.308 | 1.4 | 1.788 / 47.4 | element 5 |
| 10 | 35.107 | 5.75 | 1.84666 / 23.9 | element 6 |
| 11 | -16518.16 | d11 | air |  |
| 12 | 94.828 | 1.4 | 1.6398 / 34.5 | element 7 |
| 13 | 28.555 | 10.46 | 1.497 / 81.3 | element 8 |
| 14 | -85.07 | 0.1 | air |  |
| 15 | 28.669 | 7.54 | 1.618 / 63.4 | element 9 |
| 16 | 91.643 | 0.2 | air |  |
| 17 | 55.099 | 2.86 | 1.64 / 60.1 | element 10 |
| 18 | 74.395 | 3.48 | air |  |
| 19 | -297.878 | 1.8 | 1.84666 / 23.9 | element 11 |
| 20 | 509.166 | 23.62 | air |  |
| 21 | 45.494 | 4.34 | 1.834 / 37.2 | element 12 |
| 22 | -138.486 | 2.38 | air |  |
| 23 | -27.219 | 1.5 | 1.883 / 40.8 | element 13 |
| 24 | 334.498 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.92 | mm | 0.208 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 74.68 | mm | 0.299 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 128.04 | mm | 0.512 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 194.16 | mm | 0.777 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 15 is printed as 1.681 and taken as 1.618. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
