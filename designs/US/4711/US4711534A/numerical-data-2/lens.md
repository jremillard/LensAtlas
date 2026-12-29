# Zoom lens, 10 elements, 24.9 to 53.8 mm, f/3.5 to 4.5

- lens: US4711534A/numerical-data-2
- source: US4711534A
- example: Numerical Data 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.9 to 53.8
- f_number: 3.5 to 4.5
- half_field_deg: 41 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens able to obtain focal lengths beyond
the zooming range". It has 10 elements with spherical surfaces only. The focal length is 24.9 to
53.8 mm at f/3.5 to 4.5, with a half field of 41 to 21.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 24.9 | 3.5 | 41 | 28.84 | 1.17 | 36.260999 |
| 2 | 29 | not given | not given | 21.32 | 4.2 | 36.252636 |
| 3 | 53.8 | 4.5 | 21.9 | 0.26 | 22.49 | 36.251863 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.08 | 3.24 | 1.65844 / 50.9 | element 1 |
| 2 | 5320.68 | 0.2 | air |  |
| 3 | 132.92 | 1.43 | 1.8061 / 40.9 | element 2 |
| 4 | 18.53 | 5.78 | air |  |
| 5 | 212.85 | 1.28 | 1.804 / 46.6 | element 3 |
| 6 | 35.68 | 2.16 | air |  |
| 7 | 28.29 | 3.49 | 1.80518 / 25.4 | element 4 |
| 8 | 108.31 | d8 | air |  |
| 9 | 69.68 | 2.63 | 1.60311 / 60.7 | element 5 |
| 10 | -63.73 | 1.46 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 18.7 | 3.07 | 1.713 / 53.8 | element 6 |
| 13 | 66.73 | 4.07 | air |  |
| 14 | -51.14 | 3.8 | 1.84666 / 23.9 | element 7 |
| 15 | 20.34 | 1.24 | air |  |
| 16 | 2204.17 | 1.67 | 1.62004 / 36.3 | element 8 |
| 17 | -76.95 | 0.2 | air |  |
| 18 | 114.31 | 2.72 | 1.62004 / 36.3 | element 9 |
| 19 | -22.68 | d19 | air |  |
| 20 | 43.03 | 1.5 | 1.48749 / 70.1 | element 10 |
| 21 | 33.37 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.9 | mm | 0.0996 | printed | lens table of Numerical Data 2 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.116 | printed | lens table of Numerical Data 2 in text.md |
| f_3 | focal length | position 3 | 53.8 | mm | 0.215 | printed | lens table of Numerical Data 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
