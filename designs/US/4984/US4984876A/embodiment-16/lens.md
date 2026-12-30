# Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.63

- lens: US4984876A/embodiment-16
- source: US4984876A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.8 to 8.2
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 15.8 to 8.2 mm at f/1.63. The table gives 3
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
| 1 | 15.8 | 1.63 | not given | 8.42 | 2.5 | 1.6 | 2 | 0.132923 |
| 2 | not given | not given | not given | 4.386 | 6.534 | 1.417 | 2.183 | 0.132526 |
| 3 | 8.2 | 1.63 | not given | 1 | 9.919 | 1.602 | 1.998 | 0.132209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.053 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 14.706 | 1.2 | air |  |
| 3 | 17.065 | 4.4 | 1.713 / 53.9 | element 2 |
| 4 | -102.184 | d4 | air |  |
| 5 | -111.124 | 0.9 | 1.713 / 53.9 | element 3 |
| 6 | 6.982 | 1.5 | air |  |
| 7 | 6.976 | 2 | 1.846 / 23.8 | element 4 |
| 8 | 7.805 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.831 | 3 | 1.78831 / 47.3 | element 5 |
| 11 | -27.694 | 1.9 | air |  |
| 12 | -8.498 | 2.7 | 1.84666 / 23.8 | element 6 |
| 13 | 12.29 | 0.7 | air |  |
| 14 | -1269.454 | 3 | 1.78831 / 47.3 | element 7 |
| 15 | -9.12 | 0.1 | air |  |
| 16 | 10.662 | 3.1 | 1.78831 / 47.3 | element 8 |
| 17 | 86.436 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.8 | mm | 0.0632 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 8.2 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
