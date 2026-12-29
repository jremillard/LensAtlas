# Zoom lens, 13 elements, 71.4 to 147 mm, f/4 to 1

- lens: US4372654A/embodiment-1
- source: US4372654A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 147
- f_number: 4 to 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Telephoto zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 71.4 to 147 mm at f/4 to 1. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4 | not given | 2.836 | 25.14 | 8.785 | 52.182284 |
| 2 | 102.449 | not given | not given | 19.05 | 15.498 | 2.213 | 52.182915 |
| 3 | 147 | 1 | not given | 30.35 | 1.664 | 4.747 | 52.182927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.195 | 2 | 1.6727 / 32.17 | element 1 |
| 2 | 45.578 | 6.5 | 1.61272 / 58.58 | element 2 |
| 3 | 287.848 | 0.1 | air |  |
| 4 | 71.713 | 4 | 1.58913 / 61.25 | element 3 |
| 5 | -974.528 | d5 | air |  |
| 6 | -776.784 | 3.8 | 1.78472 / 25.7 | element 4 |
| 7 | -39.912 | 1.5 | 1.6968 / 55.46 | element 5 |
| 8 | 59.749 | 2.88 | air |  |
| 9 | -50.859 | 1.5 | 1.6968 / 55.46 | element 6 |
| 10 | 165.681 | d10 | air |  |
| 11 | 52.618 | 1.5 | 1.6727 / 32.17 | element 7 |
| 12 | 25.73 | 5.2 | 1.51823 / 58.96 | element 8 |
| 13 | -101.761 | d13 | air |  |
| 14 | 42.825 | 3.8 | 1.51633 / 64.15 | element 9 |
| 15 | 256.174 | 0.1 | air |  |
| 16 | 26.65 | 4.3 | 1.51633 / 64.15 | element 10 |
| 17 | 47.901 | 7.48 | air |  |
| 18 | 267.21 | 3.56 | 1.7552 / 27.56 | element 11 |
| 19 | 24.809 | 8.1 | air |  |
| 20 | 41.372 | 4.84 | 1.60717 / 40.36 | element 12 |
| 21 | -32.367 | 4.61 | air |  |
| 22 | -24.809 | 1.5 | 1.63854 / 55.46 | element 13 |
| 23 | -162.783 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 102.449 | mm | 0.41 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
