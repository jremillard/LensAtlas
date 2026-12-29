# Zoom lens, 11 elements, 39.7 to 101 mm, f/4.66 to 6.3

- lens: US4773744A/embodiment-1
- source: US4773744A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.7 to 101
- f_number: 4.66 to 6.3
- half_field_deg: 28.59 to 12.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system with a high
zooming ratio". It has 11 elements with spherical surfaces only. The focal length is 39.7 to 101 mm
at f/4.66 to 6.3, with a half field of 28.59 to 12.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 39.7 | 4.66 | 28.5865 | 3.799 | 18.09 | 10.043827 |
| 2 | 63.37 | not given | not given | 10.836 | 9.229 | 29.480866 |
| 3 | 101 | 6.3 | 12.0895 | 15.815 | 2.637 | 59.505721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.6939 | 1.5 | 1.834 / 37.16 | element 1 |
| 2 | 32.8369 | 1.1 | air |  |
| 3 | 41.7711 | 3.48 | 1.617 / 62.79 | element 2 |
| 4 | 298.9985 | 0.2 | air |  |
| 5 | 28.346 | 5.2 | 1.51633 / 64.15 | element 3 |
| 6 | -98.2782 | d6 | air |  |
| 7 | -33.2301 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 21.722 | 0.8 | air |  |
| 9 | 27.4664 | 2.51 | 1.80518 / 25.43 | element 5 |
| 10 | -442.8216 | 9.8233 | air |  |
| 11 | infinity | 1.9126 | air | stop |
| 12 | -145.0362 | 2.8 | 1.62004 / 36.25 | element 6 |
| 13 | -30.168 | 0.1 | air |  |
| 14 | 25.4422 | 4 | 1.58904 / 53.2 | element 7 |
| 15 | -26.8413 | 1.15 | air |  |
| 16 | -20.2236 | 1.62 | 1.74 / 28.29 | element 8 |
| 17 | 28.1734 | 2.362 | air |  |
| 18 | 56.8798 | 3.29 | 1.56873 / 63.16 | element 9 |
| 19 | -20.1313 | d19 | air |  |
| 20 | -32.6159 | 3.297 | 1.78472 / 25.68 | element 10 |
| 21 | -18.0559 | 1.5068 | air |  |
| 22 | -17.1348 | 1.6 | 1.7725 / 49.66 | element 11 |
| 23 | 125.4215 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.7 | mm | 0.159 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.37 | mm | 0.253 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
