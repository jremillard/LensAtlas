# Zoom lens, 17 elements, 9.7 to 121.01 mm, f/1.6 to 2.2

- lens: US4591244A/embodiment-3
- source: US4591244A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.7 to 121.01
- f_number: 1.6 to 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 9.7 to 121.01 mm at f/1.6 to 2.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 9.7 | 1.6 | not given | 0.99038 | 50.92201 | 5.27426 | 20.99942 |
| 2 | 34.26 | not given | not given | 32.62359 | 14.34962 | 10.21343 | 20.999276 |
| 3 | 121.01 | 2.2 | not given | 48.04898 | 3.86358 | 5.27409 | 20.998139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.4751 | 2.4 | 1.80518 / 25.36 | element 1 |
| 2 | 57.57483 | 1.5 | air |  |
| 3 | 59.81973 | 12.5 | 1.6228 / 57.03 | element 2 |
| 4 | -269.28461 | 0.2 | air |  |
| 5 | 59.54058 | 7 | 1.713 / 53.97 | element 3 |
| 6 | 270.98471 | d6 | air |  |
| 7 | 56.62441 | 1 | 1.79668 / 45.52 | element 4 |
| 8 | 16.34713 | 7.1 | air |  |
| 9 | -20.96462 | 1 | 1.6935 / 53.76 | element 5 |
| 10 | 18.03228 | 4.2 | 1.80518 / 25.36 | element 6 |
| 11 | 639.47905 | d11 | air |  |
| 12 | -26.5497 | 1 | 1.79668 / 45.52 | element 7 |
| 13 | 54.33568 | 3.3 | 1.80518 / 25.36 | element 8 |
| 14 | -166.16348 | d14 | air |  |
| 15 | -105.37465 | 6 | 1.50137 / 56.46 | element 9 |
| 16 | -24.83766 | 0.2 | air |  |
| 17 | 226.03534 | 9.5 | 1.49782 / 82.28 | element 10 |
| 18 | -22.78339 | 1 | 1.75692 / 31.7 | element 11 |
| 19 | -70.94479 | 0.2 | air |  |
| 20 | 107.58399 | 4.5 | 1.50137 / 56.46 | element 12 |
| 21 | -107.58399 | 0.2 | air |  |
| 22 | 34.69279 | 6.5 | 1.50137 / 56.46 | element 13 |
| 23 | 340.16833 | 26.74563 | air |  |
| 24 | 124.33392 | 1 | 1.79631 / 40.92 | element 14 |
| 25 | 19.23885 | 5 | air |  |
| 26 | 20.78059 | 6.5 | 1.5168 / 64.12 | element 15 |
| 27 | -33.91813 | 0.2 | air |  |
| 28 | 59.95957 | 6.5 | 1.50137 / 56.46 | element 16 |
| 29 | -16.59106 | 1 | 1.79631 / 40.92 | element 17 |
| 30 | -83.63835 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.9 | mm | 0.0916 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 34.26 | mm | 0.137 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.9 | mm | 0.0916 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 121.01 | mm | 0.484 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.9 | mm | 0.0916 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20.9994),
  `bf_2` (calculated 20.9993), `bf_3` (calculated 20.9981). The patent means something else, or the
  number was misread.
