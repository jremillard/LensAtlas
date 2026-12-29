# Zoom lens, 8 elements, 41.35 to 68.45 mm, f/3.8 to 4.8

- lens: US5381270A/lens-table-15
- source: US5381270A
- example: Lens table 15, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.35 to 68.45
- f_number: 3.8 to 4.8
- half_field_deg: 27.9 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 41.35 to 68.45 mm at f/3.8 to 4.8, with a
half field of 27.9 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 41.35 | 3.8 | 27.9 | 19.185 | 8.601632 |
| 2 | 49.55 | not given | not given | 13.255 | 18.989397 |
| 3 | 68.45 | 4.8 | 17.5 | 5 | 42.931876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.697 | 2.5 | 1.65844 / 50.9 | element 1 |
| 2 | 59.828 | 2 | air |  |
| 3 | -28.495 | 2.5 | 1.834 / 37.2 | element 2 |
| 4 | 28.332 | 0.7 | air |  |
| 5 | 48.125 | 4.55 | 1.80518 / 25.4 | element 3 |
| 6 | 21.419 | 7.1 | 1.8061 / 40.9 | element 4 |
| 7 | -25.109 | 0.2 | air |  |
| 8 | 41.523 | 2 | 1.58913 / 61 | element 5 |
| 9 | 225.907 | d9 | air |  |
| 10 | -123.128 | 2.4 | 1.79952 / 42.2 | element 6 |
| 11 | -25.427 | 0.1 | air |  |
| 12 | -49.227 | 1.5 | 1.7859 / 44.2 | element 7 |
| 13 | 141.008 | 5 | air |  |
| 14 | -15.852 | 1.2 | 1.7725 / 49.62 | element 8 |
| 15 | -37.004 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.35 | mm | 0.165 | printed | lens table of Lens table 15 in text.md |
| f_2 | focal length | position 2 | 49.55 | mm | 0.198 | printed | lens table of Lens table 15 in text.md |
| f_3 | focal length | position 3 | 68.45 | mm | 0.274 | printed | lens table of Lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
