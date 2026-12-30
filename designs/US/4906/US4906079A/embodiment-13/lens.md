# Zoom lens, 11 elements, 9.298 to 26.162 mm, f/1.4

- lens: US4906079A/embodiment-13
- source: US4906079A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.298 to 26.162
- f_number: 1.4
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements
with spherical surfaces only. The focal length is 9.298 to 26.162 mm at f/1.4, with a half field of
24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.298 | 1.4 | 24 | 0.6 | 0.501 | 17.052 | 0.246457 |
| 2 | not given | 1.4 | not given | 9.449 | 1.228 | 7.475 | 0.246409 |
| 3 | 26.162 | 1.4 | not given | 16.82 | 0.5 | 0.832 | 0.246748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.8856 | 1.75 | 1.84666 / 23.78 | element 1 |
| 2 | 19.5041 | 0.6 | air |  |
| 3 | 21.218 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 239.6605 | d4 | air |  |
| 5 | 40.0102 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 9.0012 | 4.2 | air |  |
| 7 | -20.7938 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 37.9948 | d8 | air |  |
| 9 | 22.7156 | 2.6 | 1.84666 / 23.78 | element 5 |
| 10 | -170.0296 | d10 | air |  |
| 11 | infinity | 2.5 | air | stop |
| 12 | 35.9655 | 3 | 1.7725 / 49.66 | element 6 |
| 13 | -25.7842 | 0.9 | air |  |
| 14 | -13.8639 | 1.2 | 1.84666 / 23.78 | element 7 |
| 15 | -25.2115 | 3.3702 | air |  |
| 16 | 51.9746 | 1.2 | 1.84666 / 23.78 | element 8 |
| 17 | 24.1331 | 1 | air |  |
| 18 | 56.0279 | 1.2 | 1.84666 / 23.78 | element 9 |
| 19 | 22.8461 | 1.2 | air |  |
| 20 | 30.1041 | 5.6 | 1.6968 / 55.52 | element 10 |
| 21 | -17.6131 | 0.15 | air |  |
| 22 | 19.6943 | 3 | 1.6968 / 55.52 | element 11 |
| 23 | 77.5888 | 9.5 | air |  |
| 24 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 1.3 | 1.51633 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.298 | mm | 0.0372 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 26.162 | mm | 0.105 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
