# Zoom lens, 7 elements, 36 to 68.5 mm

- lens: US4452512A/embodiment-3
- source: US4452512A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: not given
- half_field_deg: 31 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36 to 68.5 mm, with a half field of 31 to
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
| 1 | 36 | not given | 31 | 36.249 | 43.995843 |
| 2 | 68.5 | not given | 17.5 | 1.792 | 65.404986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7425 | 2.04 | 1.63854 / 55.4 | element 1 |
| 2 | 21.204 | 8.035 | air |  |
| 3 | -420.9044 | 1.94 | 1.63854 / 55.4 | element 2 |
| 4 | 46.1762 | 3.921 | air |  |
| 5 | 34.6606 | 4.17 | 1.72342 / 38 | element 3 |
| 6 | 84.0243 | d6 | air |  |
| 7 | 47.5549 | 6.345 | 1.6583 / 53.4 | element 4 |
| 8 | -86.9323 | 1.38 | air |  |
| 9 | 24.9887 | 3.521 | 1.6583 / 53.4 | element 5 |
| 10 | 97.9338 | 3.835 | air |  |
| 11 | -77.1075 | 6.447 | 1.80518 / 25.4 | element 6 |
| 12 | 23.2424 | 3.108 | air |  |
| 13 | -693.5659 | 2.845 | 1.64769 / 33.8 | element 7 |
| 14 | -28.6171 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives full angles of 62 to 35 degrees for the zoom range of the lenses of this
  invention, not for this table alone.
