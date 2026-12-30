# Zoom lens, 15 elements, 24.7 to 82.5 mm, f/3.6 to 4.6

- lens: US5528423A/embodiment-3
- source: US5528423A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 82.5
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Inner focusing zoom lens system". It has 15
elements and one aspheric surface. The focal length is 24.7 to 82.5 mm at f/3.6 to 4.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | not given | 1.7 | 12.167 | 5.5 | 37.432419 |
| 2 | 50 | 4.3 | not given | 18.77 | 4.742 | 1.9 | 52.955617 |
| 3 | 82.5 | 4.6 | not given | 29.409 | 0.8 | 0.9 | 65.397455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.513 | 2 | 1.8335 / 21 | element 1 |
| 2 | 74.074 | 4.9 | 1.618 / 63.39 | element 2 |
| 3 | 382.994 | 0.1 | air |  |
| 4 | 48.894 | 5.3 | 1.6968 / 56.47 | element 3 |
| 5 | 162.786 | d5 | air |  |
| 6 | 55.474 | 1.2 | 1.878 / 38.14 | element 4 |
| 7 | 13.407 | 5.8 | air |  |
| 8 | -39.715 | 3 | 1.67339 / 29.25 | element 5 |
| 9 | -18.519 | 1.047 | 1.7725 / 49.77 | element 6 |
| 10 | 33.245 | 0.291 | air |  |
| 11 | 27.007 | 3.2 | 1.75 / 25.14 | element 7 |
| 12 | -100 | 1.77 | air |  |
| 13 | -28.571 | 1.067 | 1.7545 / 51.57 | element 8 |
| 14 | -42.242 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 43.077 | 2.5 | 1.51728 / 69.68 | element 9 |
| 17 | -257.27 | 0.12 | air |  |
| 18 | 29.741 | 3 | 1.691 / 54.75 | element 10 |
| 19 | 183.651 | 1.6 | air |  |
| 20 | -55.769 | 2.3 | 1.691 / 54.75 | element 11 |
| 21 | -32.674 | 1.8 | air |  |
| 22 | -22.701 | 1.3 | 1.84666 / 23.82 | element 12 |
| 23 | -44.92 | d23 | air |  |
| 24 | 31.509 | 5.1 | 1.5168 / 64.2 | element 13 |
| 25 | -32.771 | 4 | air |  |
| 26 | -501.251 | 1.2 | 1.80741 / 31.59 | element 14, asphere |
| 27 | 42.214 | 2.5 | air |  |
| 28 | -112.34 | 2.5 | 1.618 / 63.39 | element 15 |
| 29 | -56.301 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 0 | -3.5584233E-05 | -5.3219723E-08 | -4.4470087E-10 | 2.6082273E-12 | -3.6865428E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
