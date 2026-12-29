# Zoom lens, 15 elements, 292.5 to 102.5 mm, f/5.6

- lens: US4492437A/embodiment-2
- source: US4492437A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 292.5 to 102.5
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 292.5 to 102.5 mm at f/5.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 292.5 | 5.6 | not given | 45.949 | 1.35 | 13 | 76.608376 |
| 2 | 170 | 5.6 | not given | 29.329 | 28.644 | 2.325 | 76.610892 |
| 3 | 102.5 | 5.6 | not given | 2.5 | 44.008 | 13.791 | 76.610607 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.527 | 5.7 | 1.48749 / 70.15 | element 1 |
| 2 | -381.033 | 0.15 | air |  |
| 3 | 93.089 | 6.3 | 1.48749 / 70.15 | element 2 |
| 4 | -1001.161 | 2.3 | 1.80518 / 25.43 | element 3 |
| 5 | 216.492 | d5 | air |  |
| 6 | 1517.358 | 4 | 1.80518 / 25.43 | element 4 |
| 7 | -54.061 | 1.4 | 1.60311 / 60.74 | element 5 |
| 8 | 60.071 | 4 | air |  |
| 9 | -50.01 | 1.4 | 1.713 / 53.93 | element 6 |
| 10 | 140.251 | d10 | air |  |
| 11 | 175.853 | 5 | 1.58913 / 61.11 | element 7 |
| 12 | -29.412 | 1.3 | 1.8075 / 35.45 | element 8 |
| 13 | -58.937 | d13 | air |  |
| 14 | 119.485 | 4.639 | 1.48749 / 70.15 | element 9 |
| 15 | -86.617 | 0.5 | air |  |
| 16 | -184.191 | 1.2 | 1.74 / 37.53 | element 10 |
| 17 | 316.456 | 0.534 | air |  |
| 18 | 72.721 | 4.028 | 1.48749 / 70.15 | element 11 |
| 19 | -185.759 | 27.986 | air |  |
| 20 | -77.742 | 1 | 1.671 / 51.77 | element 12 |
| 21 | 32.792 | 2.6 | 1.65446 / 33.86 | element 13 |
| 22 | 61.429 | 26.014 | air |  |
| 23 | -1183.263 | 3.5 | 1.62135 / 61.28 | element 14 |
| 24 | -120.007 | 1.2 | air |  |
| 25 | 207.084 | 3.5 | 1.5168 / 64.12 | element 15 |
| 26 | -214.656 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.5 | mm | 1.17 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names it beside the variable space after surface 13, without its place there.
