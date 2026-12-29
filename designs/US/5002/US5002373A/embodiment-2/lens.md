# Zoom lens, 11 elements, 39.5 to 101 mm, f/4.66 to 6.45

- lens: US5002373A/embodiment-2
- source: US5002373A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 101
- f_number: 4.66 to 6.45
- half_field_deg: 28.7 to 19.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system of inner focus type". It
has 11 elements with spherical surfaces only. The focal length is 39.5 to 101 mm at f/4.66 to 6.45,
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
| 1 | 39.5 | 4.66 | 28.7 | 3.668 | 18.236 | 10.011522 |
| 2 | 63.4 | not given | not given | 11.581 | 9.829 | 28.687434 |
| 3 | 101 | 6.45 | 19.75 | 16.102 | 3.607 | 58.652079 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 415.3053 | 1.65 | 1.834 / 37.16 | element 1 |
| 2 | 29.3553 | 1.1 | air |  |
| 3 | 38.9038 | 3.48 | 1.60311 / 60.7 | element 2 |
| 4 | 208.7133 | 0.2 | air |  |
| 5 | 27.144 | 5.1985 | 1.55963 / 61.17 | element 3 |
| 6 | -94.8389 | d6 | air |  |
| 7 | -33.8343 | 1.6 | 1.7725 / 49.66 | element 4 |
| 8 | 21.994 | 0.76 | air |  |
| 9 | 28.9672 | 2.51 | 1.80518 / 25.43 | element 5 |
| 10 | -216.423 | 8.2083 | air |  |
| 11 | infinity | 3.4987 | air | stop |
| 12 | -264.1953 | 2.764 | 1.64769 / 33.8 | element 6 |
| 13 | -37.384 | 0.3 | air |  |
| 14 | 33.3986 | 3.9262 | 1.61484 / 51.17 | element 7 |
| 15 | -29.054 | 1.06 | air |  |
| 16 | -21.2987 | 1.539 | 1.74 / 28.29 | element 8 |
| 17 | 28.9445 | 0.8573 | air |  |
| 18 | 41.9368 | 4.2286 | 1.60311 / 60.7 | element 9 |
| 19 | -20.4237 | d19 | air |  |
| 20 | -29.3671 | 3.9353 | 1.7847 / 26.22 | element 10 |
| 21 | -17.6703 | 1.6505 | air |  |
| 22 | -16.9018 | 1.7821 | 1.7725 / 49.66 | element 11 |
| 23 | 150.1884 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63.4 | mm | 0.254 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
