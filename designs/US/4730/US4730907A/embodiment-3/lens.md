# Zoom lens, 9 elements, 100 to 186.5 mm

- lens: US4730907A/embodiment-3
- source: US4730907A
- example: Embodiment 3, in text.md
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
| 1 | 100 | not given | not given | 62.524 | 10.014 | 106.518457 |
| 2 | 138 | not given | not given | 26.901 | 34.922 | 106.346183 |
| 3 | 186.5 | not given | not given | 2.565 | 67.087 | 105.685169 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.759 | 4.36 | 1.6968 / 55.5 | element 1 |
| 2 | 46.109 | 20.7 | air |  |
| 3 | -189.424 | 3.86 | 1.6968 / 55.5 | element 2 |
| 4 | -436.516 | 0.28 | air |  |
| 5 | 58.239 | 6.9 | 1.78472 / 25.7 | element 3 |
| 6 | 71.219 | d6 | air |  |
| 7 | 65.405 | 9.25 | 1.62041 / 60.3 | element 4 |
| 8 | -284.555 | 6.35 | air |  |
| 9 | 62.534 | 9.94 | 1.6516 / 58.67 | element 5 |
| 10 | -140.312 | 5.52 | 1.74077 / 27.79 | element 6 |
| 11 | 302.355 | 3.31 | air |  |
| 12 | -103.484 | 2.48 | 1.834 / 37.2 | element 7 |
| 13 | 56.398 | 5.47 | air |  |
| 14 | -1097.121 | 6.4 | 1.72342 / 38 | element 8 |
| 15 | -60.387 | d15 | air |  |
| 16 | -87.445 | 4.17 | 1.50137 / 56.4 | element 9 |
| 17 | -87.567 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 186.5 | mm | 0.746 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the cemented doublet, which begins with surface 9, is just behind the
  stop.
