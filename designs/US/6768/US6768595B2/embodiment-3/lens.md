# Zoom projection lens, 13 elements, 0.996 mm

- lens: US6768595B2/embodiment-3
- source: US6768595B2
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.995 to 1.2636
- f_number: not given
- half_field_deg: not given
- magnification: -0.017
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Five-group zoom lens and
projection display device including it". It has 13 elements with spherical surfaces only. The focal
length is 0.995 to 1.2636 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 57.485 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.995 | not given | not given | 0.335 | 0.333 | 0.088 | 0.246 | 0.006219 |
| 2 | 1.1144 | not given | not given | 0.258 | 0.205 | 0.172 | 0.366 | 0.007098 |
| 3 | 1.2636 | not given | not given | 0.193 | 0.041 | 0.256 | 0.512 | 0.007018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.399 | 0.186 | 1.51633 / 64.1 | element 1 |
| 2 | -5.426 | 0.005 | air |  |
| 3 | 2.393 | 0.047 | 1.497 / 81.5 | element 2 |
| 4 | 0.733 | 0.342 | air |  |
| 5 | -1.099 | 0.044 | 1.60562 / 43.7 | element 3 |
| 6 | 3.001 | d6 | air |  |
| 7 | -3.42 | 0.136 | 1.804 / 46.6 | element 4 |
| 8 | -1.247 | 0.006 | air |  |
| 9 | 1.237 | 0.147 | 1.83481 / 42.7 | element 5 |
| 10 | 9.688 | 0.363 | air |  |
| 11 | -11.635 | 0.041 | 1.51633 / 64.1 | element 6 |
| 12 | 1.609 | d12 | air |  |
| 13 | 1.24 | 0.03 | 1.834 / 37.2 | element 7 |
| 14 | 0.612 | 0.187 | 1.713 / 53.9 | element 8 |
| 15 | -3.182 | d15 | air |  |
| 16 | 2.545 | 0.03 | 1.78472 / 25.7 | element 9 |
| 17 | 0.955 | d17 | air |  |
| 18 | -0.604 | 0.037 | 1.84666 / 23.8 | element 10 |
| 19 | 4.172 | 0.229 | 1.62041 / 60.3 | element 11 |
| 20 | -0.854 | 0.005 | air |  |
| 21 | -253.248 | 0.183 | 1.804 / 46.6 | element 12 |
| 22 | -1.341 | 0.005 | air |  |
| 23 | 2.083 | 0.162 | 1.84666 / 23.8 | element 13 |
| 24 | -11.052 | 0.383 | air |  |
| 25 | infinity | 0.982 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.995 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.1144 | mm | 0.008 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 1.2636 | mm | 0.008 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of positions 2 and 3 are the printed zoom ratios times the shortest focal
  length. All lengths of the patent are divided by about the shortest focal length.
- Object distance: calculated from the printed magnification at the short end, -0.017. With it the
  image stays in its place at all three positions, at the end of the glass block.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.