# Zoom lens, 10 elements, 52.9 to 80.1 mm

- lens: US4303311A/embodiment-2
- source: US4303311A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.9 to 80.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Short distance zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 52.9 to 80.1 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 52.9 | not given | not given | 403.8934 | 36.533 | 27.9013 | 37 |
| 2 | 65.3 | not given | not given | 403.8934 | 22.0641 | 9.3444 | 70 |
| 3 | 80.1 | not given | not given | 403.8934 | 6.8608 | 8.474 | 86.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.912 | 10.2 | 1.59507 / 35.6 | element 1 |
| 2 | -398.128 | 0.9 | air |  |
| 3 | 231.32 | 1.9 | 1.6779 / 55.5 | element 2 |
| 4 | 47 | 8.5 | air |  |
| 5 | -250.27 | 1.9 | 1.713 / 53.9 | element 3 |
| 6 | 34.11 | 6.9 | air |  |
| 7 | 41.2 | 4.9 | 1.56965 / 49.5 | element 4 |
| 8 | 552.564 | d8 | air |  |
| 9 | 47.04 | 2.8 | 1.6583 / 57.3 | element 5 |
| 10 | -173.84 | 0.1 | air |  |
| 11 | 24.2 | 3.79 | 1.6968 / 55.6 | element 6 |
| 12 | 45.77 | 4.89 | air |  |
| 13 | -146.51 | 1.9 | 1.80518 / 25.5 | element 7 |
| 14 | 23.2 | 5.3 | air |  |
| 15 | 141.79 | 9.6 | 1.62588 / 35.6 | element 8 |
| 16 | -33.244 | d16 | air |  |
| 17 | -70 | 1.5 | 1.62041 / 60.3 | element 9 |
| 18 | -768.8 | 3 | 1.6223 / 53.1 | element 10 |
| 19 | -98.862 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.9 | mm | 0.212 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 65.3 | mm | 0.261 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 80.1 | mm | 0.32 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The magnification from -1/8 to -1/5 and the F-number from 5.6 to 8.4 along the zoom range, for
  both examples. The end that belongs to each is not said; -1/8 fits the first position.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed Bf is the distance to the image of the near object, d0 = 403.8934 in front of surface
  1.
