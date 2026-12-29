# Zoom lens, 14 elements, 1 to 7.6 mm, f/1.4 to 2.2

- lens: US4892397A/example-4
- source: US4892397A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.4 to 2.2
- half_field_deg: 25.4 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic lens having ghost image
prevented from appearing". It has 14 elements with spherical surfaces only. The focal length is 1 to
7.6 mm at f/1.4 to 2.2, with a half field of 25.4 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.4 | 0.13 | 2.45 | 0.28 | 0.942575 |
| 2 | 2.76 | not given | not given | 1.6 | 0.58 | 0.67 | 0.9512 |
| 3 | 7.6 | 2.2 | 3.55 | 2.4 | 0.37 | 0.08 | 0.965867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.92 | 0.16 | 1.80518 / 25.4 | element 1 |
| 2 | 3.73 | 0.66 | 1.60311 / 60.7 | element 2 |
| 3 | -9.55 | 0.01 | air |  |
| 4 | 3.07 | 0.4 | 1.6968 / 55.5 | element 3 |
| 5 | 8.98 | d5 | air |  |
| 6 | 18.55 | 0.08 | 1.7725 / 49.6 | element 4 |
| 7 | 1.26 | 0.34 | air |  |
| 8 | -1.54 | 0.07 | 1.6968 / 55.5 | element 5 |
| 9 | 1.54 | 0.23 | 1.84666 / 23.9 | element 6 |
| 10 | -5622.78 | d10 | air |  |
| 11 | -2.58 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -23.59 | d12 | air |  |
| 13 | 12.41 | 0.46 | 1.63854 / 55.4 | element 8 |
| 14 | -2.25 | 0.08 | air |  |
| 15 | infinity | 0.17 | air | stop |
| 16 | 3.94 | 0.49 | 1.60311 / 60.7 | element 9 |
| 17 | -3.94 | 0.15 | air |  |
| 18 | -2.13 | 0.13 | 1.80518 / 25.4 | element 10 |
| 19 | -31.57 | 0.01 | air |  |
| 20 | 2.41 | 0.52 | 1.58267 / 46.4 | element 11 |
| 21 | -7.1 | 1.44 | air |  |
| 22 | 31.28 | 0.08 | 1.834 / 37.2 | element 12 |
| 23 | 1.44 | 0.14 | air |  |
| 24 | 5.83 | 0.24 | 1.49831 / 65 | element 13 |
| 25 | -2.72 | 0.01 | air |  |
| 26 | 1.52 | 0.34 | 1.56384 / 60.7 | element 14 |
| 27 | -12.89 | 0.42 | air |  |
| 28 | infinity | 0.34 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.76 | mm | 0.011 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
