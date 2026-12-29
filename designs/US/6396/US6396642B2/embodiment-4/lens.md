# Zoom lens, 9 elements, 4.79 to 10.6 mm, f/1.49

- lens: US6396642B2/embodiment-4
- source: US6396642B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 10.6
- f_number: 1.49
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 9
elements with spherical surfaces only. The focal length is 4.79 to 10.6 mm at f/1.49. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d21 |
|---|---|---|---|---|---|---|
| 1 | 4.79 | 1.49 | not given | 18.24 | 1.2 | 4.787053 |
| 2 | 7.66 | not given | not given | 6.63 | 3.71 | 4.789449 |
| 3 | 10.6 | 1.49 | not given | 1.23 | 6.31 | 4.786135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.33 | 1.06 | 1.62041 / 60.3 | element 1 |
| 2 | 15.92 | 3.55 | air |  |
| 3 | -111.71 | 1 | 1.61272 / 58.7 | element 2 |
| 4 | 23.88 | d4 | air |  |
| 5 | 38.92 | 2.56 | 1.80518 / 25.4 | element 3 |
| 6 | -20.58 | 0.92 | air |  |
| 7 | -10.93 | 1.18 | 1.80518 / 25.4 | element 4 |
| 8 | 29.97 | 1.45 | air |  |
| 9 | 71.64 | 3.93 | 1.816 / 46.6 | element 5 |
| 10 | -12.48 | 0.1 | air |  |
| 11 | 13.15 | 2.3 | 1.83481 / 42.7 | element 6 |
| 12 | 35.4 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -16.39 | 2.56 | 1.7552 / 27.5 | element 7 |
| 15 | 11.02 | 1.18 | air |  |
| 16 | 22.29 | 3.1 | 1.713 / 53.9 | element 8 |
| 17 | -12.06 | 0.1 | air |  |
| 18 | 14.22 | 2.02 | 1.5168 / 64.2 | element 9 |
| 19 | -151.52 | 0 | air |  |
| 20 | infinity | 5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.79 | mm | 0.0192 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.66 | mm | 0.0306 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.79 | mm | 0.0192 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 10.6 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.79 | mm | 0.0192 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
