# Zoom lens, 10 elements, 38.803 to 110.513 mm, f/4.1 to 8.2

- lens: US5666229A/embodiment-12
- source: US5666229A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.803 to 110.513
- f_number: 4.1 to 8.2
- half_field_deg: 29.3 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.803 to 110.513 mm at f/4.1 to 8.2,
with a half field of 29.3 to 10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8032 | 4.1 | 29.3 | 2.1349 | 4.0186 | 2.2605 | 15.0698 | 9.738539 |
| 2 | 110.5132 | 8.2 | 10.8 | 15.9488 | 1.507 | 4.7721 | 1.2558 | 53.06914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.6311 | 3.642 | 1.5186 / 69.98 | element 1 |
| 2 | -40.2867 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -70.8697 | d3 | air |  |
| 4 | -20.1996 | 1.256 | 1.7481 / 52.3 | element 3 |
| 5 | 22.4492 | 1.005 | air |  |
| 6 | 19.781 | 1.758 | 1.86074 / 23.01 | element 4 |
| 7 | 54.9186 | d7 | air |  |
| 8 | 124.3705 | 1.884 | 1.5186 / 69.98 | element 5 |
| 9 | -25.1309 | d9 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 37.8178 | 3.265 | 1.53996 / 59.6 | element 6 |
| 12 | -10.9017 | 1.256 | 1.80518 / 25.35 | element 7 |
| 13 | -21.5565 | d13 | air |  |
| 14 | -164.4925 | 2.888 | 1.80518 / 25.35 | element 8 |
| 15 | -27.463 | 1.223 | air |  |
| 16 | -44.5542 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | -1507.8848 | 3.998 | air |  |
| 18 | -15.8427 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -207.8983 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8032 | mm | 0.155 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 110.5132 | mm | 0.442 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.7398 | mm | 0.039 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.0727 | mm | 0.212 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
