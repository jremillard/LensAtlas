# Zoom lens, 7 elements, 26.25 to 8.75 mm

- lens: US7903343B2/example-1
- source: US7903343B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26.25 to 8.75
- f_number: not given
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom eyepiece lens system". It has 7 elements with
spherical surfaces only. The focal length is 26.25 to 8.75 mm, with a half field of 33 degrees. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d9 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 26.25 | not given | not given | 26.47 | 8.2 | 3.59 | -6.037206 |
| 2 | 8.75 | not given | 33 | 0.67 | 13.37 | 36.43 | -18.256669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 1.3 | 1.7552 / 27.6 | element 1 |
| 2 | 36 | 6.8 | 1.62041 / 60.1 | element 2 |
| 3 | -32.37 | d3 | air |  |
| 4 | 48.5 | 1.5 | 1.80518 / 25.3 | element 3 |
| 5 | 25 | 10 | 1.62041 / 60.1 | element 4 |
| 6 | -80 | 0.3 | air |  |
| 7 | 50 | 4.7 | 1.6935 / 53.4 | element 5, conic |
| 8 | -91.413 | d8 | air | conic |
| 9 | infinity | d9 | air | stop |
| 10 | -31 | 4.4 | 1.79504 / 28.6 | element 6 |
| 11 | -15 | 1.2 | 1.62374 / 47.1 | element 7 |
| 12 | 31 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -7 |
| 8 | -7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.25 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -6.04 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -18.26 | mm | 0.073 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
