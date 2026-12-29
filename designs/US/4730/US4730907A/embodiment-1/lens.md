# Zoom lens, 9 elements, 100 to 186.5 mm

- lens: US4730907A/embodiment-1
- source: US4730907A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 186.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 100 to 186.5 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 100 | not given | not given | 60.76 | 9.02 | 106.497032 |
| 2 | 138 | not given | not given | 26.61 | 34.38 | 106.306953 |
| 3 | 186.5 | not given | not given | 3.28 | 67.12 | 105.629164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.354 | 4.42 | 1.6968 / 55.5 | element 1 |
| 2 | 44.247 | 19.35 | air |  |
| 3 | -387.983 | 3.59 | 1.6968 / 55.5 | element 2 |
| 4 | 410.861 | 0.28 | air |  |
| 5 | 63.918 | 7.24 | 1.7552 / 27.5 | element 3 |
| 6 | 97.865 | d6 | air |  |
| 7 | 85.164 | 8.83 | 1.6516 / 58.7 | element 4 |
| 8 | -305.402 | 6.61 | air |  |
| 9 | 53.253 | 10.75 | 1.62041 / 60.3 | element 5 |
| 10 | -129.178 | 2.53 | 1.76182 / 26.5 | element 6 |
| 11 | 553.391 | 5.6 | air |  |
| 12 | -189.913 | 2.35 | 1.783 / 36.2 | element 7 |
| 13 | 49.284 | 4.54 | air |  |
| 14 | -358.404 | 5.52 | 1.72825 / 28.5 | element 8 |
| 15 | -66.234 | d15 | air |  |
| 16 | -99.29 | 4.58 | 1.50137 / 56.4 | element 9 |
| 17 | -96.695 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 186.5 | mm | 0.746 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the cemented doublet, which begins with surface 9, is just behind the
  stop.
