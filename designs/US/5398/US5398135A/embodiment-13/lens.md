# Zoom lens, 7 elements, 39.3 to 101.3 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-13
- source: US5398135A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 101.3
- f_number: 4.6 to 9.2
- half_field_deg: 28.4 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 39.3 to 101.3 mm at f/4.6 to 9.2, with a half field of 28.4 to
12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.6 | 28.4 | 13.46 | 8.133221 |
| 2 | 63 | not given | not given | 7.64 | 28.212641 |
| 3 | 101.3 | 9.2 | 12.1 | 4 | 60.582886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.924 | 2.91 | 1.51823 / 58.96 | element 1 |
| 2 | 144.58 | 1.48 | air |  |
| 3 | -28.862 | 6.52 | 1.8475 / 43.03 | element 2 |
| 4 | 10.362 | 9.42 | 1.64328 / 47.94 | element 3 |
| 5 | -38.35 | 0.17 | air |  |
| 6 | 28.908 | 4.5 | 1.497 / 81.61 | element 4 |
| 7 | -20.864 | d7 | air |  |
| 8 | -40.286 | 2.76 | 1.62012 / 49.82 | element 5 |
| 9 | -16.815 | 2.59 | air |  |
| 10 | -15.594 | 1.5 | 1.713 / 53.94 | element 6 |
| 11 | -178.68 | 3.58 | air |  |
| 12 | -13.497 | 1.5 | 1.497 / 81.61 | element 7 |
| 13 | -44.178 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
