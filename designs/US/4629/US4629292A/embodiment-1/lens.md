# Zoom lens, 12 elements, 71.7 to 204 mm, f/4

- lens: US4629292A/embodiment-1
- source: US4629292A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.7 to 204
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small telephoto zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 71.7 to 204 mm at f/4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 71.7 | 4 | not given | 2.676 | 30.909 | 16.247 | 57.560068 |
| 2 | 120.941 | 4 | not given | 27.67 | 19.949 | 2.213 | 57.560343 |
| 3 | 204 | 4 | not given | 42.488 | 1.462 | 5.882 | 57.560215 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.681 | 2.5 | 1.76182 / 26.6 | element 1 |
| 2 | 69.33 | 6.5 | 1.58913 / 61.3 | element 2 |
| 3 | -1038.455 | 0.2 | air |  |
| 4 | 84.754 | 5 | 1.58913 / 61.3 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -312.4 | 3.6 | 1.84666 / 23.8 | element 4 |
| 7 | -38.993 | 1.5 | 1.713 / 53.9 | element 5 |
| 8 | 51.61 | 3.8 | air |  |
| 9 | -45.354 | 1.5 | 1.6968 / 55.5 | element 6 |
| 10 | 289.218 | d10 | air |  |
| 11 | 116.18 | 6.1 | 1.56883 / 56 | element 7 |
| 12 | -29.903 | 1.5 | 1.7552 / 27.5 | element 8 |
| 13 | -56.514 | d13 | air |  |
| 14 | 34.56 | 6 | 1.56883 / 56 | element 9 |
| 15 | 529.24 | 7.22 | air |  |
| 16 | -116.18 | 2 | 1.80518 / 25.5 | element 10 |
| 17 | 170.977 | 20.31 | air |  |
| 18 | 137.015 | 5 | 1.58144 / 40.9 | element 11 |
| 19 | -52.829 | 9.48 | air |  |
| 20 | -25.22 | 2 | 1.713 / 53.9 | element 12 |
| 21 | -50.5 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.7 | mm | 0.287 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.561 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 120.941 | mm | 0.484 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.561 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 204 | mm | 0.816 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.561 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
