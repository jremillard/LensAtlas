# Zoom lens, 10 elements, 72 to 204 mm, f/4.1 to 5.7

- lens: US5325233A/embodiment-2
- source: US5325233A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 204
- f_number: 4.1 to 5.7
- half_field_deg: 16.74 to 5.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens utilizing inner focus system". It has 10
elements with spherical surfaces only. The focal length is 72 to 204 mm at f/4.1 to 5.7, with a half
field of 16.74 to 5.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.0001 | 4.1 | 16.74 | 0.8549 | 13.7406 | 30.6538 | 19.3116 | 48.652231 |
| 2 | 140.0002 | not given | not given | 24.4941 | 15.2253 | 13.6228 | 11.2187 | 72.297975 |
| 3 | 204.0003 | 5.7 | 5.86 | 40.2659 | 18.3728 | 4.1957 | 1.7264 | 88.075803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.977 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 37.217 | 0.5 | air |  |
| 3 | 38.774 | 7 | 1.5168 / 64.1 | element 2 |
| 4 | -273.833 | d4 | air |  |
| 5 | infinity | 1.5 | 1.6968 / 55.6 | element 3 |
| 6 | 21.608 | 1 | air |  |
| 7 | 22.8 | 3 | 1.69895 / 30.1 | element 4 |
| 8 | 64.302 | d8 | air |  |
| 9 | -43.117 | 1.5 | 1.7481 / 52.3 | element 5 |
| 10 | -103.293 | d10 | air |  |
| 11 | 270.461 | 3 | 1.6935 / 53.8 | element 6 |
| 12 | -45.926 | 0.2 | air |  |
| 13 | 43.718 | 5 | 1.5186 / 70.1 | element 7 |
| 14 | -36.08 | 1.7 | 1.80518 / 25.4 | element 8 |
| 15 | -201.171 | d15 | air |  |
| 16 | 80.888 | 3.5 | 1.75692 / 31.7 | element 9 |
| 17 | -43.802 | 1 | air |  |
| 18 | -43.117 | 1.5 | 1.74443 / 49.5 | element 10 |
| 19 | 28.12 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0001 | mm | 0.288 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.6472 | mm | 0.195 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 140.0002 | mm | 0.56 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.2865 | mm | 0.289 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 204.0003 | mm | 0.816 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 88.0583 | mm | 0.352 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
