# Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.4

- lens: US4621905A/example-1
- source: US4621905A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.2 to 1.4
- half_field_deg: 24.4 to 4.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Fast compact zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 5.7 mm at f/1.2 to 1.4, with a half field of
24.4 to 4.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 24.4 | 0.1815 | 2.5904 | 0.3592 | 0.893506 |
| 2 | 2.8 | not given | not given | 1.931 | 0.6226 | 0.5776 | 0.89488 |
| 3 | 5.7 | 1.4 | 4.55 | 2.658 | 0.3084 | 0.1648 | 0.898052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.892 | 0.23 | 1.80518 / 25.4 | element 1 |
| 2 | 4.692 | 0.92 | 1.60311 / 60.7 | element 2 |
| 3 | -11.615 | 0.02 | air |  |
| 4 | 3.641 | 0.51 | 1.6968 / 55.5 | element 3 |
| 5 | 10.977 | d5 | air |  |
| 6 | 10.296 | 0.11 | 1.7725 / 49.6 | element 4 |
| 7 | 1.602 | 0.44 | air |  |
| 8 | -2.011 | 0.11 | 1.735 / 49.8 | element 5 |
| 9 | 2.012 | 0.36 | 1.84666 / 23.9 | element 6 |
| 10 | -36.378 | d10 | air |  |
| 11 | -2.501 | 0.11 | 1.6968 / 55.5 | element 7 |
| 12 | -31.827 | d12 | air |  |
| 13 | 7.239 | 0.48 | 1.713 / 33.8 | element 8 |
| 14 | -2.911 | 0.02 | air |  |
| 15 | infinity | 0.68 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.23 | air | stop |
| 18 | 5.153 | 0.34 | 1.717 / 47.9 | element 9 |
| 19 | -16.432 | 0.32 | air |  |
| 20 | -2.012 | 0.11 | 1.84666 / 23.9 | element 10 |
| 21 | -4.057 | 0.02 | air |  |
| 22 | 2.052 | 0.44 | 1.6968 / 55.5 | element 11 |
| 23 | 9.61 | 0.93 | air |  |
| 24 | 4.314 | 0.13 | 1.80518 / 25.4 | element 12 |
| 25 | 1.301 | 0.3 | air |  |
| 26 | -18.306 | 0.28 | 1.51633 / 64.1 | element 13 |
| 27 | -2.838 | 0.02 | air |  |
| 28 | 1.749 | 0.48 | 1.6485 / 53 | element 14 |
| 29 | -6.271 | 0.23 | air |  |
| 30 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
