# Zoom lens, 12 elements, 72 to 145.14 mm, f/4.5

- lens: US4630899A/table-1
- source: US4630899A
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 145.14
- f_number: 4.5
- half_field_deg: 18.58 to 9.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having movable diaphragm". It has
12 elements with spherical surfaces only. The focal length is 72 to 145.14 mm at f/4.5, with a half
field of 18.58 to 9.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.5 | 18.58 | 5.012 | 29.575 | 1 | 82.278172 |
| 2 | 108.06 | 4.5 | not given | 20.568 | 14.019 | 16.556 | 82.244846 |
| 3 | 145.14 | 4.5 | 9.42 | 31.598 | 2.989 | 27.586 | 82.232223 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.524 | 9 | 1.66672 / 48.3 | element 1 |
| 2 | -66.109 | 2.5 | 1.7552 / 27.5 | element 2 |
| 3 | -245.758 | d3 | air |  |
| 4 | -136.158 | 1.35 | 1.60311 / 60.7 | element 3 |
| 5 | 60.767 | 2.44 | air |  |
| 6 | -64.282 | 1.35 | 1.60311 / 60.7 | element 4 |
| 7 | 50.461 | 3.5 | 1.7552 / 27.5 | element 5 |
| 8 | -5835.54 | d8 | air |  |
| 9 | 226.548 | 3.47 | 1.60311 / 60.7 | element 6 |
| 10 | -68.358 | 0.15 | air |  |
| 11 | 62.124 | 1.4 | 1.7552 / 27.5 | element 7 |
| 12 | 29.935 | 4.4 | 1.60311 / 60.7 | element 8 |
| 13 | 338.354 | 4.4 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -48.874 | 1.2 | 1.53996 / 59.5 | element 9 |
| 16 | 23644.7 | 0.15 | air |  |
| 17 | 38.239 | 3.31 | 1.66755 / 41.9 | element 10 |
| 18 | -1218.25 | 5.74 | air |  |
| 19 | -134.584 | 1.1 | 1.6398 / 34.5 | element 11 |
| 20 | 35.217 | 6.61 | air |  |
| 21 | 239.927 | 3.23 | 1.6935 / 53.2 | element 12 |
| 22 | -48.356 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 108.06 | mm | 0.432 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 145.14 | mm | 0.581 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
