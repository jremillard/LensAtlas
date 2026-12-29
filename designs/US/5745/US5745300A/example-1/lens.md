# Zoom lens, 21 elements, 11.28 to 169.22 mm, f/1.6 to 1.8

- lens: US5745300A/example-1
- source: US5745300A
- example: Example 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.28 to 169.22
- f_number: 1.6 to 1.8
- half_field_deg: 26 to 1.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of the inner focus type". It has 21
elements with spherical surfaces only. The focal length is 11.28 to 169.22 mm at f/1.6 to 1.8, with
a half field of 26 to 1.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d22 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 11.28 | 1.6 | 26 | 8.49 | 110.05 | 2.05 | 6.010169 |
| 2 | 43.77 | not given | not given | 55.79 | 48.77 | 16.03 | 6.01319 |
| 3 | 169.22 | 1.8 | 1.85 | 78.03 | 2.07 | 40.49 | 6.037729 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3554.41 | 3.09 | 1.874 / 35.3 | element 1 |
| 2 | 152.88 | 1.57 | air |  |
| 3 | 172.06 | 15.39 | 1.43875 / 95 | element 2 |
| 4 | -278.47 | 14.04 | air |  |
| 5 | 160.87 | 13.76 | 1.497 / 81.6 | element 3 |
| 6 | -336.03 | 0.21 | air |  |
| 7 | 86.37 | 11.25 | 1.51633 / 64.2 | element 4 |
| 8 | 225.21 | d8 | air |  |
| 9 | 70.95 | 1.65 | 1.7725 / 49.6 | element 5 |
| 10 | 29.2 | 6.76 | air |  |
| 11 | -2104.5 | 1.51 | 1.7725 / 49.6 | element 6 |
| 12 | 59.82 | 8.57 | air |  |
| 13 | -32.42 | 1.51 | 1.7725 / 49.6 | element 7 |
| 14 | 345.76 | 4.32 | 1.92286 / 21.3 | element 8 |
| 15 | -65.28 | d15 | air |  |
| 16 | -535.12 | 6.13 | 1.48749 / 70.2 | element 9 |
| 17 | -50.92 | 0.21 | air |  |
| 18 | 263.61 | 8.55 | 1.64 / 60.1 | element 10 |
| 19 | -47.42 | 1.65 | 1.80518 / 25.4 | element 11 |
| 20 | -147.42 | 0.21 | air |  |
| 21 | 53.82 | 7.03 | 1.48749 / 70.2 | element 12 |
| 22 | -646.25 | d22 | air |  |
| 23 | infinity | 4.1 | air | stop |
| 24 | -34.54 | 0.96 | 1.6516 / 58.5 | element 13 |
| 25 | 24.78 | 3.36 | 1.69895 / 30.1 | element 14 |
| 26 | 49.32 | 6.58 | air |  |
| 27 | -29.97 | 1.03 | 1.64 / 60.1 | element 15 |
| 28 | -2416.74 | 6 | 1.68893 / 31.1 | element 16 |
| 29 | -27.45 | 23.38 | air |  |
| 30 | 101.35 | 8.48 | 1.48749 / 70.2 | element 17 |
| 31 | -28.6 | 1.51 | 1.7552 / 27.5 | element 18 |
| 32 | -38.07 | 0.14 | air |  |
| 33 | 175.76 | 1.31 | 1.7552 / 27.5 | element 19 |
| 34 | 27.12 | 6.72 | 1.51118 / 51 | element 20 |
| 35 | -276.56 | 0.76 | air |  |
| 36 | 43.76 | 3.99 | 1.48749 / 70.2 | element 21 |
| 37 | infinity | 5.7 | air |  |
| 38 | infinity | 47.57 | 1.51633 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.28 | mm | 0.0451 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 43.77 | mm | 0.175 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 169.22 | mm | 0.677 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
