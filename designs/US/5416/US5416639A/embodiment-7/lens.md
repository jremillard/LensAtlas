# Zoom lens, 17 elements, 40.1 to 59.9 mm, f/2.2

- lens: US5416639A/embodiment-7
- source: US5416639A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.1 to 59.9
- f_number: 2.2
- half_field_deg: 28.35 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 40.1 to 59.9 mm at f/2.2, with a half field of 28.35 to
19.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 40.1 | 2.2 | 28.35 | 16.965 | 1.497 | 6.706 | 37.727249 |
| 2 | 50 | not given | not given | 8.963 | 10.8 | 5.43 | 37.628628 |
| 3 | 59.9 | 2.2 | 19.85 | 2.491 | 18.152 | 2.192 | 40.232704 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7066.1589 | 1.1762 | 1.834 / 37.16 | element 1 |
| 2 | 45.3679 | 3.8512 | air |  |
| 3 | 234.2121 | 1.614 | 1.59551 / 39.21 | element 2 |
| 4 | 81.1349 | 0.4993 | air |  |
| 5 | 53.0793 | 4.6837 | 1.84666 / 23.78 | element 3 |
| 6 | 563.0834 | 2.4928 | air |  |
| 7 | -95.0232 | 1.1991 | 1.53113 / 62.44 | element 4 |
| 8 | 202.8226 | 1.3991 | 1.74 / 28.29 | element 5 |
| 9 | 134.4132 | d9 | air |  |
| 10 | 105.7047 | 5.2659 | 1.8061 / 40.95 | element 6 |
| 11 | -82.9131 | 0.7038 | air |  |
| 12 | 57.6589 | 1.5955 | 1.834 / 37.16 | element 7 |
| 13 | 44.7414 | 9.1937 | 1.6968 / 55.52 | element 8 |
| 14 | -48.9894 | 1.8041 | 1.84666 / 23.78 | element 9 |
| 15 | -3333.4457 | d15 | air |  |
| 16 | infinity | 4.1772 | air | stop |
| 17 | 101.5239 | 2.5241 | 1.80518 / 25.43 | element 10 |
| 18 | 45.9697 | 1.6219 | air |  |
| 19 | 34.552 | 3.5052 | 1.53172 / 48.9 | element 11 |
| 20 | 124.3129 | 2.4994 | air |  |
| 21 | -38.4675 | 1.5667 | 1.60311 / 60.7 | element 12 |
| 22 | 23.5327 | 3.4095 | 1.84666 / 23.78 | element 13 |
| 23 | 61.0593 | d23 | air |  |
| 24 | -504.2578 | 1.3495 | 1.80518 / 25.43 | element 14 |
| 25 | 53.4891 | 0.6071 | air |  |
| 26 | 97.8294 | 1.2996 | 1.84666 / 23.78 | element 15 |
| 27 | 41.4667 | 7.0261 | 1.6228 / 57.06 | element 16 |
| 28 | -30.3024 | 0.2564 | air |  |
| 29 | 50.9312 | 6.1001 | 1.8061 / 40.95 | element 17 |
| 30 | 312.7578 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 59.9 | mm | 0.24 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
