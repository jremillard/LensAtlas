# Zoom lens, 7 elements, 39.2 to 102 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-15
- source: US5398135A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 102
- f_number: 4.6 to 9.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 39.2 to 102 mm at f/4.6 to 9.2, with a half field of 28.4 to 12
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.2 | 4.6 | 28.4 | 14.04 | 8.653018 |
| 2 | 63.2 | not given | not given | 8.03 | 30.151092 |
| 3 | 102 | 9.2 | 12 | 4.3 | 64.915535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.281 | 2.38 | 1.56732 / 42.84 | element 1 |
| 2 | 59.527 | 1.47 | air |  |
| 3 | -22.688 | 2.99 | 1.835 / 42.98 | element 2 |
| 4 | 10.85 | 9 | 1.63854 / 55.45 | element 3 |
| 5 | -27.173 | 0.1 | air |  |
| 6 | 31.164 | 3.83 | 1.48749 / 70.44 | element 4 |
| 7 | -21.004 | d7 | air |  |
| 8 | -35.612 | 2.85 | 1.58144 / 40.89 | element 5 |
| 9 | -15.663 | 2.7 | air |  |
| 10 | -14.677 | 1.5 | 1.7725 / 49.62 | element 6 |
| 11 | -88.065 | 3.31 | air |  |
| 12 | -13.779 | 1.5 | 1.48749 / 70.44 | element 7 |
| 13 | -35.118 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
