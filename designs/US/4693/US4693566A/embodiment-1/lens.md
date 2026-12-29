# Zoom lens, 14 elements, 144.75 to 76.852 mm, f/2.9 to 105.45

- lens: US4693566A/embodiment-1
- source: US4693566A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 144.75 to 76.852
- f_number: 2.9 to 105.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 144.75 to 76.852 mm at f/2.9 to 105.45. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 144.75 | 2.9 | not given | 35.274 | 1.543 | 11.035 | 41.739622 |
| 2 | 105.454 | not given | not given | 23.785 | 19.93 | 4.137 | 41.789908 |
| 3 | 76.852 | 105.454 | not given | 8.458 | 32.757 | 6.637 | 41.817227 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.481 | 5.67 | 1.62041 / 60.27 | element 1 |
| 2 | -356.821 | 0.35 | air |  |
| 3 | 108.681 | 6.08 | 1.62041 / 60.27 | element 2 |
| 4 | -291.731 | 3.78 | 1.7552 / 27.51 | element 3 |
| 5 | 179.863 | d5 | air |  |
| 6 | -155.584 | 2.1 | 1.50378 / 66.81 | element 4 |
| 7 | 48.282 | 5.77 | air |  |
| 8 | -62.366 | 2.1 | 1.48749 / 70.15 | element 5 |
| 9 | 47.373 | 3.78 | 1.80518 / 25.43 | element 6 |
| 10 | 119.176 | d10 | air |  |
| 11 | 89.052 | 2.89 | 1.84666 / 23.88 | element 7 |
| 12 | 56.498 | 5.27 | 1.5713 / 52.92 | element 8 |
| 13 | -217.669 | d13 | air |  |
| 14 | 47.702 | 5.15 | 1.617 / 62.79 | element 9 |
| 15 | -1657.732 | 0.55 | air |  |
| 16 | 49.122 | 8.03 | 1.617 / 62.79 | element 10 |
| 17 | -43.869 | 2.08 | 1.79952 / 42.24 | element 11 |
| 18 | 44.133 | 20.47 | air |  |
| 19 | 277.752 | 4.87 | 1.6393 / 44.88 | element 12 |
| 20 | -40.774 | 9.41 | air |  |
| 21 | -29.245 | 2.37 | 1.6393 / 44.88 | element 13 |
| 22 | -536.761 | 2.98 | air |  |
| 23 | 85.973 | 3.19 | 1.6968 / 56.49 | element 14 |
| 24 | 316.952 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 144.75 | mm | 0.579 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 105.454 | mm | 0.422 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 76.852 | mm | 0.307 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
