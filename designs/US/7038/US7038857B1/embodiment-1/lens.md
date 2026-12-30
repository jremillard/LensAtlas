# Zoom projection lens, 11 elements, 21.333 to 27.636 mm, f/2.4 to 2.73

- lens: US7038857B1/embodiment-1
- source: US7038857B1
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.333 to 27.636
- f_number: 2.4 to 2.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asia Optical Co., Inc. from the patent "Projection zoom lens". It has 11
elements with spherical surfaces only. The focal length is 21.333 to 27.636 mm at f/2.4 to 2.73. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 21.333 | 2.4 | not given | 15.961 | 33 |
| 2 | 24.4907 | 2.57 | not given | 9.094 | 35.92 |
| 3 | 27.6359 | 2.73 | not given | 3.813 | 38.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.7 | 4.46 | 1.58913 / 61.2 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 52.3 | 2.55 | 1.48749 / 70.21 | element 2 |
| 4 | 20 | 8.38 | air |  |
| 5 | -172.4 | 1.6 | 1.83481 / 42.72 | element 3 |
| 6 | 26.4 | 10.52 | air |  |
| 7 | 40.3 | 9.6 | 1.84666 / 23.8 | element 4 |
| 8 | 85.81 | d8 | air |  |
| 9 | 70.2 | 3.78 | 1.72916 / 54.68 | element 5 |
| 10 | -70.2 | 0.1 | air |  |
| 11 | 36.6 | 2.61 | 1.83481 / 42.72 | element 6 |
| 12 | 158.9 | 3 | air |  |
| 13 | -43 | 7.24 | 1.8044 / 39.58 | element 7 |
| 14 | 15.1 | 0 | air |  |
| 15 | 15.1 | 9.5 | 1.497 / 81.61 | element 8 |
| 16 | -106 | 0.1 | air |  |
| 17 | 26.2 | 3.44 | 1.83481 / 42.72 | element 9 |
| 18 | -44.8 | 0.11 | air |  |
| 19 | -139.4 | 0.9 | 1.68893 / 31.1 | element 10 |
| 20 | 18 | 1.73 | air |  |
| 21 | 67.7 | 2.02 | 1.804 / 46.58 | element 11 |
| 22 | -67.7 | d22 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.41 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.333 | mm | 0.0853 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24.4907 | mm | 0.098 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 27.6359 | mm | 0.111 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is between two elements of the second group and moves with it.
  The table does not say where.
