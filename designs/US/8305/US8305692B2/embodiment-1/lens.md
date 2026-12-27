# Zoom lens, 14 elements, 61.5 to 52.358 mm, f/2.06 to 4.1

- lens: US8305692B2/embodiment-1
- source: US8305692B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 52.358
- f_number: 2.06 to 4.1
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Macro lens". It has 14 elements with spherical
surfaces only. The focal length is 61.5 to 52.358 mm at f/2.06 to 4.1, with a half field of 13.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 2.06 | 13.3 | 1.5848 | 17.2873 | 13.2179 | 1.8205 | 41.772359 |
| 2 | 65.1885 | 2.46 | 13.3 | 4.6948 | 14.1774 | 10.5905 | 4.4479 | 28.877577 |
| 3 | 52.3578 | 4.1 | 13.3 | 17.4252 | 1.447 | 1.5 | 13.5384 | -10.417379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 607.1412 | 2.8588 | 1.8061 / 33.3 | element 1 |
| 2 | -150.8774 | 0.2 | air |  |
| 3 | 106.5613 | 3.2664 | 1.8061 / 40.9 | element 2 |
| 4 | -386.7796 | 0.2 | air |  |
| 5 | 52.1704 | 5.9043 | 1.497 / 81.6 | element 3 |
| 6 | -63.6877 | 1.2 | 1.7552 / 27.5 | element 4 |
| 7 | 63.6877 | 0.2 | air |  |
| 8 | 33.344 | 4.0301 | 1.497 / 81.6 | element 5 |
| 9 | -900.5149 | d9 | air |  |
| 10 | -141.8233 | 1.2 | 1.804 / 46.6 | element 6 |
| 11 | 24.1327 | 3.7206 | air |  |
| 12 | -53.8762 | 1 | 1.5168 / 64.2 | element 7 |
| 13 | 29.0865 | 3.3409 | 1.84666 / 23.8 | element 8 |
| 14 | 243.7428 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 229.923 | 3.862 | 1.6968 / 55.5 | element 9 |
| 17 | -50.2559 | 0.2 | air |  |
| 18 | 62.0642 | 5.3744 | 1.7725 / 49.6 | element 10 |
| 19 | -44.0094 | 1.2 | 1.72825 / 28.5 | element 11 |
| 20 | 35.9734 | 1.69 | air |  |
| 21 | 45.2188 | 4.7774 | 1.6968 / 55.5 | element 12 |
| 22 | -88.548 | d22 | air |  |
| 23 | -58.5066 | 1 | 1.54072 / 47.2 | element 13 |
| 24 | 43.5528 | 2.321 | 1.84666 / 23.8 | element 14 |
| 25 | 88 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 65.1885 | mm | 0.261 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 52.3578 | mm | 0.209 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
