# Zoom lens, 11 elements, 39.49 to 101 mm, f/4.66 to 6.38

- lens: US5002373A/embodiment-4
- source: US5002373A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.49 to 101
- f_number: 4.66 to 6.38
- half_field_deg: 28.7 to 19.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system of inner focus type". It
has 11 elements with spherical surfaces only. The focal length is 39.49 to 101 mm at f/4.66 to 6.38,
with a half field of 28.7 to 19.75 degrees. The table gives 3 positions.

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
| 1 | 39.49 | 4.66 | 28.7 | 3.732 | 17.823 | 10.12204 |
| 2 | 63.4 | not given | not given | 11.529 | 9.597 | 28.796909 |
| 3 | 101 | 6.38 | 19.745 | 16.237 | 3.518 | 58.358233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 414.8764 | 1.5161 | 1.834 / 37.16 | element 1 |
| 2 | 29.4481 | 1.1001 | air |  |
| 3 | 37.6915 | 3.48 | 1.617 / 62.79 | element 2 |
| 4 | 212.2179 | 0.2007 | air |  |
| 5 | 27.1089 | 5.1997 | 1.53996 / 59.57 | element 3 |
| 6 | -96.7632 | d6 | air |  |
| 7 | -34.3526 | 1.6008 | 1.7725 / 49.66 | element 4 |
| 8 | 22.0426 | 0.7742 | air |  |
| 9 | 30.0957 | 2.5102 | 1.80518 / 25.43 | element 5 |
| 10 | -191.1137 | 8.2165 | air |  |
| 11 | infinity | 3.4924 | air | stop |
| 12 | -207.671 | 2.7728 | 1.64769 / 33.8 | element 6 |
| 13 | -36.4365 | 0.3002 | air |  |
| 14 | 32.2618 | 4.0186 | 1.61484 / 51.17 | element 7 |
| 15 | -28.618 | 1.085 | air |  |
| 16 | -21.3225 | 1.5474 | 1.74 / 28.29 | element 8 |
| 17 | 28.9181 | 0.8487 | air |  |
| 18 | 42.6353 | 4.2202 | 1.60311 / 60.7 | element 9 |
| 19 | -20.5612 | d19 | air |  |
| 20 | -29.2738 | 3.9408 | 1.7847 / 26.22 | element 10 |
| 21 | -17.6023 | 1.6425 | air |  |
| 22 | -16.8277 | 1.7892 | 1.7725 / 49.66 | element 11 |
| 23 | 141.0844 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.49 | mm | 0.158 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 63.4 | mm | 0.254 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
