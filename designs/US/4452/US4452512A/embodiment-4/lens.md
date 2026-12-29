# Zoom lens, 7 elements, 36 to 68 mm

- lens: US4452512A/embodiment-4
- source: US4452512A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: not given
- half_field_deg: 31 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36 to 68 mm, with a half field of 31 to
17.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | not given | 31 | 36.743 | 47.012182 |
| 2 | 68 | not given | 17.5 | 0.599 | 68.586638 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7155 | 2.24 | 1.6228 / 57.1 | element 1 |
| 2 | 23.0467 | 8.014 | air |  |
| 3 | 583.0754 | 2.14 | 1.6228 / 57.1 | element 2 |
| 4 | 37.4587 | 4.698 | air |  |
| 5 | 32.383 | 4.23 | 1.6398 / 34.5 | element 3 |
| 6 | 74.6168 | d6 | air |  |
| 7 | 52.9675 | 3.498 | 1.691 / 54.8 | element 4 |
| 8 | -127.281 | 0.202 | air |  |
| 9 | 23.6257 | 3.652 | 1.641 / 56.9 | element 5 |
| 10 | 105.906 | 5.191 | air |  |
| 11 | -81.9425 | 2.989 | 1.80518 / 25.4 | element 6 |
| 12 | 21.7018 | 5.257 | air |  |
| 13 | 196.271 | 4.241 | 1.60342 / 38 | element 7 |
| 14 | -28.1096 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives full angles of 62 to 35 degrees for the zoom range of the lenses of this
  invention, not for this table alone.
