# Zoom lens, 10 elements, 38.815 to 110.516 mm, f/4 to 8

- lens: US5606460A/embodiment-3
- source: US5606460A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.815 to 110.516
- f_number: 4 to 8
- half_field_deg: 29.5 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 38.815 to 110.516 mm at f/4 to 8, with a half field of 29.5 to
10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 38.8146 | 4 | 29.5 | 2.1349 | 5.0233 | 12.5581 | 11.75616 |
| 2 | 62.4853 | 5.5 | 18.8 | 9.6698 | 3.1395 | 6.907 | 26.29427 |
| 3 | 110.516 | 8 | 10.9 | 17.2047 | 1.2558 | 1.2558 | 53.64148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.1982 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -113.3634 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | 7506.208 | d3 | air |  |
| 4 | -23.7196 | 1.256 | 1.7481 / 52.3 | element 3 |
| 5 | 21.8789 | 1.005 | air |  |
| 6 | 22.7657 | 1.758 | 1.86074 / 23.01 | element 4 |
| 7 | 76.8698 | d7 | air |  |
| 8 | infinity | 1.884 | air | stop |
| 9 | 44.3102 | 1.884 | 1.5186 / 69.98 | element 5 |
| 10 | -31.3119 | 0.126 | air |  |
| 11 | 46.5835 | 3.014 | 1.5168 / 64.1 | element 6 |
| 12 | -11.7664 | 1.256 | 1.80518 / 25.35 | element 7 |
| 13 | -21.7079 | d13 | air |  |
| 14 | -48.5717 | 2.888 | 1.80518 / 25.35 | element 8 |
| 15 | -21.3746 | 0.628 | air |  |
| 16 | -61.7549 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | -760.9659 | 4.395 | air |  |
| 18 | -13.1379 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -88.9699 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8146 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 62.4853 | mm | 0.25 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 110.516 | mm | 0.442 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.7555 | mm | 0.047 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.2929 | mm | 0.105 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.6373 | mm | 0.215 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
