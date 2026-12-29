# Zoom lens, 16 elements, 100 to 300 mm, f/4.5 to 5.6

- lens: US4639096A/example-2
- source: US4639096A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 4.5 to 5.6
- half_field_deg: 12.2 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High range zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 100 to 300 mm at f/4.5 to 5.6, with a half field
of 12.2 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 12.2 | 2.49 | 34.69 | 26.27 | 98.054783 |
| 2 | 172 | not given | not given | 26.08 | 19.1 | 18.74 | 125.24846 |
| 3 | 300 | 5.6 | 4.1 | 44.61 | 1.3 | 18.36 | 146.720831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.16 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 58.75 | 9 | 1.51633 / 64.1 | element 2 |
| 3 | -349.68 | 0.2 | air |  |
| 4 | 167.47 | 3.5 | 1.48749 / 70.1 | element 3 |
| 5 | 462.4 | d5 | air |  |
| 6 | -264.41 | 1 | 1.72 / 50.2 | element 4 |
| 7 | 32.86 | 3.6 | 1.84666 / 23.9 | element 5 |
| 8 | 68.29 | 5.26 | air |  |
| 9 | -56.21 | 5 | 1.834 / 37.2 | element 6 |
| 10 | -25.57 | 1 | 1.7725 / 49.6 | element 7 |
| 11 | 527.75 | d11 | air |  |
| 12 | 1254.01 | 7.03 | 1.53996 / 59.5 | element 8 |
| 13 | -32.93 | 3.18 | 1.84666 / 23.9 | element 9 |
| 14 | -62.4 | 0.13 | air |  |
| 15 | 108.31 | 4.38 | 1.57309 / 42.6 | element 10 |
| 16 | -141.91 | d16 | air |  |
| 17 | 62.9 | 6 | 1.57501 / 41.5 | element 11 |
| 18 | -87.67 | 2 | 1.66755 / 41.9 | element 12 |
| 19 | 54.82 | 3.49 | air |  |
| 20 | -136.05 | 4 | 1.7725 / 49.6 | element 13 |
| 21 | -73.19 | 25.91 | air |  |
| 22 | -38.46 | 3 | 1.7725 / 49.6 | element 14 |
| 23 | -42.25 | 0.1 | air |  |
| 24 | 67.31 | 5.5 | 1.64 / 60.1 | element 15 |
| 25 | -89.08 | 3 | 1.51742 / 52.4 | element 16 |
| 26 | 51.59 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 172 | mm | 0.688 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
