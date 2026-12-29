# Zoom lens, 14 elements, 292.5 to 102.5 mm, f/5.6

- lens: US4492437A/embodiment-4
- source: US4492437A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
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

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 14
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 292.5 | 5.6 | not given | 46.98 | 1.35 | 11.5 | 96.813057 |
| 2 | 170 | 5.6 | not given | 29.929 | 28.091 | 1.811 | 96.808296 |
| 3 | 102.5 | 5.6 | not given | 2.5 | 43.093 | 14.237 | 96.808426 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.941 | 5.3 | 1.4952 / 79.74 | element 1 |
| 2 | -326.449 | 0.15 | air |  |
| 3 | 101.109 | 6.3 | 1.48749 / 70.15 | element 2 |
| 4 | -537.135 | 2.3 | 1.80518 / 25.43 | element 3 |
| 5 | 339.697 | d5 | air |  |
| 6 | -2873.067 | 4 | 1.80518 / 25.43 | element 4 |
| 7 | -50.263 | 1.4 | 1.61272 / 58.52 | element 5 |
| 8 | 60.007 | 4 | air |  |
| 9 | -50.145 | 1.4 | 1.6968 / 55.52 | element 6 |
| 10 | 156.528 | d10 | air |  |
| 11 | 204.337 | 5 | 1.58913 / 61.11 | element 7 |
| 12 | -30.676 | 1.3 | 1.8075 / 35.45 | element 8 |
| 13 | -58.282 | d13 | air |  |
| 14 | 175.703 | 3.827 | 1.5168 / 64.12 | element 9 |
| 15 | -67.854 | 1.562 | 1.80518 / 25.43 | element 10 |
| 16 | -107.607 | 43.081 | air |  |
| 17 | 102.208 | 1.289 | 1.76182 / 26.55 | element 11 |
| 18 | 92.92 | 3.896 | 1.58913 / 61.11 | element 12 |
| 19 | -370.621 | 0.5 | air |  |
| 20 | 84.751 | 3 | 1.80518 / 25.43 | element 13 |
| 21 | 211.613 | 1 | 1.7003 / 47.67 | element 14 |
| 22 | 39.027 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.5 | mm | 1.17 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names it beside the variable space after surface 13, without its place there.
