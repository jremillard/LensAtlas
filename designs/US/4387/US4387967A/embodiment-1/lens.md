# Zoom lens, 13 elements, 33 to 8.73 mm, f/1.26

- lens: US4387967A/embodiment-1
- source: US4387967A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 33 to 8.73
- f_number: 1.26
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Optical system for use in single lens
reflex cameras". It has 13 elements with spherical surfaces only. The focal length is 33 to 8.73 mm
at f/1.26, with a half field of 6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 33 | 1.26 | 6 | 17.7 | 0.8 | 6.3 | 5.680016 |
| 2 | 8.73 | not given | not given | 0.7 | 17 | 7.1 | 5.634516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.512 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 33.152 | 1.5 | air |  |
| 3 | 38.724 | 6.2 | 1.6405 / 60.08 | element 2 |
| 4 | infinity | 0.1 | air |  |
| 5 | 26.281 | 6.9 | 1.6405 / 60.08 | element 3 |
| 6 | 169.775 | d6 | air |  |
| 7 | 123.964 | 1 | 1.6405 / 60.08 | element 4 |
| 8 | 9.026 | 4.4 | air |  |
| 9 | -30.992 | 0.9 | 1.56873 / 63.1 | element 5 |
| 10 | 22.881 | 0.6 | air |  |
| 11 | 17.214 | 2.2 | 1.80518 / 25.43 | element 6 |
| 12 | 39.676 | d12 | air |  |
| 13 | 28 | 4.2 | 1.62041 / 60.29 | element 7 |
| 14 | -13.3 | 1 | 1.733 / 28.24 | element 8 |
| 15 | -64.057 | d15 | air |  |
| 16 | infinity | 7 | 1.62588 / 35.7 |  |
| 17 | infinity | 3.5 | air |  |
| 18 | 26.419 | 2 | 1.6405 / 60.08 | element 9 |
| 19 | -39.539 | 0.2 | air |  |
| 20 | 20.518 | 3.5 | 1.62135 / 61.28 | element 10 |
| 21 | 71.826 | 1.5 | air |  |
| 22 | -26.604 | 3 | 1.74 / 28.26 | element 11 |
| 23 | -168.07 | 1.5 | air |  |
| 24 | -974.393 | 3.6 | 1.6405 / 60.08 | element 12 |
| 25 | -73.788 | 0.2 | air |  |
| 26 | 19.202 | 3.5 | 1.6405 / 60.08 | element 13 |
| 27 | 39.469 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.68 | mm | 0.0227 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.73 | mm | 0.0349 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
