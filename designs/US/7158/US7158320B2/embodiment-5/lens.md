# Zoom lens, 14 elements, 93.84 to 289.72 mm, f/4.68 to 5.88

- lens: US7158320B2/embodiment-5
- source: US7158320B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 93.84 to 289.72
- f_number: 4.68 to 5.88
- half_field_deg: 13 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 14 elements with spherical surfaces only. The focal length is 93.84 to
289.72 mm at f/4.68 to 5.88, with a half field of 13 to 4.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 93.84 | 4.68 | 13 | 6.75 | 33.56 | 0.7 | 23.55 | 38.815659 |
| 2 | 164.88 | not given | not given | 32.74 | 17.34 | 16.92 | 15.37 | 47.008749 |
| 3 | 289.72 | 5.88 | 4.25 | 53.48 | 5.14 | 29.12 | 1.09 | 61.284512 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 391.425 | 3.75 | 1.51633 / 64.1 | element 1 |
| 2 | -245.16 | 0.15 | air |  |
| 3 | 59.937 | 2.4 | 1.72825 / 28.5 | element 2 |
| 4 | 45.47 | 0.1 | 1.72104 / 12.55 | element 3 |
| 5 | 43.258 | 7.25 | 1.51633 / 64.1 | element 4 |
| 6 | 195.033 | d6 | air |  |
| 7 | -77.525 | 1.3 | 1.806098 / 40.9 | element 5 |
| 8 | 29.09 | 1.7 | air |  |
| 9 | 32.99 | 3.6 | 1.805181 / 25.4 | element 6 |
| 10 | 359.854 | d10 | air |  |
| 11 | infinity | 8 | air | stop |
| 12 | 359.312 | 1.3 | 1.805181 / 25.4 | element 7 |
| 13 | 59.965 | 4.7 | 1.517417 / 52.4 | element 8 |
| 14 | -37.847 | d14 | air |  |
| 15 | 238.772 | 3.4 | 1.51633 / 64.1 | element 9 |
| 16 | -28.556 | 1.3 | 1.800999 / 35 | element 10 |
| 17 | -167.645 | 0.15 | air |  |
| 18 | 46.89 | 3.25 | 1.582673 / 46.4 | element 11 |
| 19 | -102.145 | d19 | air |  |
| 20 | -182.411 | 1.2 | 1.712995 / 53.9 | element 12 |
| 21 | 36.059 | 1.84 | air |  |
| 22 | -351.197 | 1.2 | 1.712995 / 53.9 | element 13 |
| 23 | 24.217 | 3.1 | 1.72825 / 28.5 | element 14 |
| 24 | 151.241 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 93.84 | mm | 0.375 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 164.88 | mm | 0.66 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 289.72 | mm | 1.16 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
