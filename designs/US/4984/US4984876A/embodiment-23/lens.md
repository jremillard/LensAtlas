# Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.53

- lens: US4984876A/embodiment-23
- source: US4984876A
- example: Embodiment 23, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.8 to 10.2
- f_number: 1.53
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 19.8 to 10.2 mm at f/1.53. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.8 | 1.53 | not given | 11.007 | 2.8 | 1.6 | 2 | 0.650311 |
| 2 | not given | not given | not given | 5.196 | 8.611 | 1.477 | 2.123 | 0.649884 |
| 3 | 10.2 | 1.53 | not given | 1 | 12.807 | 1.753 | 1.847 | 0.649302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.737 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 17.165 | 1.3 | air |  |
| 3 | 19.729 | 3.95 | 1.713 / 53.9 | element 2 |
| 4 | -129.683 | d4 | air |  |
| 5 | -57.733 | 1 | 1.713 / 53.9 | element 3 |
| 6 | 9.296 | 1.7 | air |  |
| 7 | 9.837 | 2.4 | 1.84666 / 23.8 | element 4 |
| 8 | 12.555 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -75.036 | 2.1 | 1.7725 / 49.8 | element 5 |
| 11 | -16.68 | 0.1 | air |  |
| 12 | 8.824 | 2.9 | 1.7725 / 49.8 | element 6 |
| 13 | -142.727 | 0.5 | air |  |
| 14 | -31.305 | 3.9 | 1.80518 / 25.4 | element 7 |
| 15 | 6.935 | 1.1 | air |  |
| 16 | 17.8 | 2.8 | 1.78831 / 47.3 | element 8 |
| 17 | -19.209 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.8 | mm | 0.0792 | printed | lens table of Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
