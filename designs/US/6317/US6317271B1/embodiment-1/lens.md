# Zoom lens, 14 elements, 45.3 to 88 mm, f/2.8

- lens: US6317271B1/embodiment-1
- source: US6317271B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.3 to 88
- f_number: 2.8
- half_field_deg: 26 to 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 45.3 to 88 mm at f/2.8, with a half field
of 26 to 13.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 45.3 | 2.8 | 26 | 37.153 | 6.753 | 12.25 | 42.312391 |
| 2 | 73 | not given | 16.4 | 8.415 | 14.109 | 4.894 | 49.667233 |
| 3 | 88 | 2.8 | 13.6 | 1.2 | 17.703 | 1.3 | 53.260032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.921 | 2.977 | 1.68893 / 31.1 | element 1 |
| 2 | -2900.666 | 0.2 | air |  |
| 3 | 194.588 | 1.5 | 1.60311 / 60.7 | element 2 |
| 4 | 36.543 | 8.407 | air |  |
| 5 | -125.53 | 1.5 | 1.60311 / 60.7 | element 3 |
| 6 | 87.284 | 0.2 | air |  |
| 7 | 60.66 | 3.436 | 1.80518 / 25.4 | element 4 |
| 8 | 143.093 | d8 | air |  |
| 9 | 69.915 | 4.97 | 1.6968 / 55.5 | element 5 |
| 10 | -121.83 | 0.2 | air |  |
| 11 | 48.508 | 6.715 | 1.48749 / 70.2 | element 6 |
| 12 | -66.356 | 1.5 | 1.84666 / 23.9 | element 7 |
| 13 | 100.678 | 0.2 | air |  |
| 14 | 49.433 | 3.752 | 1.7725 / 49.6 | element 8 |
| 15 | 241.022 | d15 | air |  |
| 16 | infinity | 2.173 | air | stop in the patent, stop |
| 17 | -73.514 | 2.473 | 1.80518 / 25.4 | 16 in the patent, element 9 |
| 18 | -40.426 | 1.5 | 1.48749 / 70.2 | 17 in the patent, element 10 |
| 19 | 33.1 | 3.125 | air | 18 in the patent |
| 20 | -64.396 | 1.5 | 1.48749 / 70.2 | 19 in the patent, element 11 |
| 21 | 556.546 | d21 | air | 20 in the patent |
| 22 | 79.309 | 5.004 | 1.618 / 63.4 | 21 in the patent, element 12 |
| 23 | -40.67 | 0.2 | air | 22 in the patent |
| 24 | 103.712 | 3.554 | 1.618 / 63.4 | 23 in the patent, element 13 |
| 25 | -92.239 | 2.946 | air | 24 in the patent |
| 26 | -35.287 | 1.5 | 1.66446 / 35.8 | 25 in the patent, element 14 |
| 27 | -154.669 | d27 | air | 26 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.3 | mm | 0.181 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.31 | mm | 0.169 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 73 | mm | 0.292 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.67 | mm | 0.199 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.26 | mm | 0.213 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
