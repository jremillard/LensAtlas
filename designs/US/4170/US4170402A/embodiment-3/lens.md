# Zoom lens, 11 elements, 1 to 1.458 mm

- lens: US4170402A/embodiment-3
- source: US4170402A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.458
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Very compact wide-angle zoom lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 to 1.458 mm. The table gives
2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 1.1889 | 0.0378 | 1.530042 |
| 2 | 1.458 | not given | not given | 0.4151 | 0.0901 | 1.933164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4225 | 0.0816 | 1.713 / 53.9 | element 1 |
| 2 | 1.1551 | 0.4082 | air |  |
| 3 | -33.2515 | 0.2041 | 1.80518 / 25.4 | element 2 |
| 4 | -2.6202 | 0.0612 | 1.50137 / 56.4 | element 3 |
| 5 | 1.4239 | d5 | air |  |
| 6 | 2.6396 | 0.4412 | 1.68893 / 31.1 | element 4 |
| 7 | 0.9257 | 0.3633 | 1.6516 / 58.7 | element 5 |
| 8 | -1.8282 | 0.0041 | air |  |
| 9 | 1.4003 | 0.0657 | 1.72342 / 38 | element 6 |
| 10 | 0.6641 | d10 | air |  |
| 11 | 0.6873 | 0.1102 | 1.7859 / 44.1 | element 7 |
| 12 | 6.3436 | 0.1224 | air |  |
| 13 | -0.814 | 0.0506 | 1.72 / 43.7 | element 8 |
| 14 | 0.7542 | 0.26 | 1.66998 / 39.3 | element 9 |
| 15 | -0.8544 | 0.0531 | air |  |
| 16 | 2.1073 | 0.0612 | 1.78472 / 25.7 | element 10 |
| 17 | 0.8296 | 0.0694 | air |  |
| 18 | -6.8119 | 0.0816 | 1.58913 / 61.1 | element 11 |
| 19 | -1.0722 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.458 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 19 is printed as 1.0722 and taken as -1.0722. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
