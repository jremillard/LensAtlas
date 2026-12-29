# Zoom lens, 8 elements, 1 to 2 mm, f/3.5 to 4.82

- lens: US6813091B2/embodiment-3
- source: US6813091B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 3.5 to 4.82
- half_field_deg: 25.55 to 13.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and photographing apparatus
having the same". It has 8 elements with spherical surfaces only. The focal length is 1 to 2 mm at
f/3.5 to 4.82, with a half field of 25.55 to 13.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 25.55 | 1.24 | 0.61 | 0.66 | 0.132 |
| 2 | 1.43 | not given | not given | 0.71 | 1.28 | 0.52 | 0.140046 |
| 3 | 2 | 4.82 | 13.45 | 0.13 | 1.52 | 0.87 | 0.140269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.428 | 0.15 | 1.712995 / 53.9 | element 1 |
| 2 | -5.844 | 0.03 | air |  |
| 3 | 3.723 | 0.08 | 1.719995 / 50.2 | element 2 |
| 4 | 0.685 | 0.21 | air |  |
| 5 | -9.539 | 0.07 | 1.517417 / 52.4 | element 3 |
| 6 | 2.897 | 0.03 | air |  |
| 7 | 0.991 | 0.19 | 1.84666 / 23.9 | element 4 |
| 8 | 1.762 | d8 | air |  |
| 9 | infinity | 0.01 | air | stop |
| 10 | 0.974 | 0.29 | 1.882997 / 40.8 | element 5 |
| 11 | -1.815 | 0.02 | air |  |
| 12 | -1.225 | 0.26 | 1.761821 / 26.5 | element 6 |
| 13 | 0.82 | 0.07 | air |  |
| 14 | 2.229 | 0.29 | 1.712995 / 53.9 | element 7 |
| 15 | -1.672 | d15 | air |  |
| 16 | 3.307 | 0.19 | 1.696797 / 55.5 | element 8 |
| 17 | -10 | d17 | air |  |
| 18 | infinity | 0.31 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.43 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
