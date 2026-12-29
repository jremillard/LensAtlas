# Wide-angle lens, 10 elements, 100 mm, f/2.8

- lens: US5477388A/embodiment-5
- source: US5477388A
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has
10 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 765.025 | 21.857 | 1.7847 / 26.05 | element 1 |
| 2 | infinity | 5.464 | 1.77279 / 49.45 | element 2 |
| 3 | 97.48 | 105.464 | air | conic |
| 4 | 191.485 | 24.59 | 1.77279 / 49.45 | element 3 |
| 5 | 81.967 | 107.65 | 1.60342 / 38.02 | element 4 |
| 6 | 497.718 | 1.639 | air |  |
| 7 | 157.923 | 43.715 | 1.62374 / 47.1 | element 5 |
| 8 | -8253.032 | 16.393 | air |  |
| 9 | -790.556 | 19.672 | 1.58913 / 61.09 | element 6 |
| 10 | -55.464 | 10.928 | 1.74443 / 49.52 | element 7 |
| 11 | -183.059 | 11.475 | air |  |
| 12 | -250.013 | 29.508 | 1.80518 / 25.35 | element 8 |
| 13 | 353.551 | 10.928 | air |  |
| 14 | -245.901 | 14.754 | 1.62041 / 60.14 | element 9 |
| 15 | -98.36 | 1.092 | air |  |
| 16 | 398.906 | 20.764 | 1.62041 / 60.14 | element 10 |
| 17 | -216.742 | 201.662 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the shape of surface 3 is told in the text.
- Stop: the text puts the diaphragm between the front and the rear lens group. The lens table does
  not mark the place.
