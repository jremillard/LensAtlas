# Zoom lens, 9 elements, 14.8 to 7.65 mm, f/1.63

- lens: US4984876A/embodiment-32
- source: US4984876A
- example: Embodiment 32, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.8 to 7.65
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 14.8 to 7.65 mm at f/1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d20 |
|---|---|---|---|---|---|---|
| 1 | 14.8 | 1.63 | not given | 9.818 | 1.5 | 0.647867 |
| 2 | not given | not given | not given | 5.954 | 5 | 0.647848 |
| 3 | 7.65 | 1.63 | not given | 1 | 7.32 | 0.647757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.331 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 16.131 | 1.1 | air |  |
| 3 | 19.104 | 5.7 | 1.7725 / 49.8 | element 2 |
| 4 | -119.429 | d4 | air |  |
| 5 | 24.423 | 0.9 | 1.781 / 44.6 | element 3 |
| 6 | 8.241 | 2.4 | air |  |
| 7 | -11.348 | 0.9 | 1.717 / 47.9 | element 4 |
| 8 | 16.762 | 2.3 | 1.8466 / 23.8 | element 5 |
| 9 | -38.695 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 9.009 | 2.8 | 1.7725 / 49.8 | element 6 |
| 12 | -22.169 | 1.9 | air |  |
| 13 | -8.124 | 1.9 | 1.84666 / 23.8 | element 7 |
| 14 | 12.121 | 1 | air |  |
| 15 | -797.728 | 3.3 | 1.7425 / 52.5 | element 8 |
| 16 | -9.076 | 0.1 | air |  |
| 17 | 12.014 | 4.4 | 1.7425 / 52.5 | element 9 |
| 18 | -67.356 | 2 | air |  |
| 19 | infinity | 8 | 1.5168 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.8 | mm | 0.0592 | printed | lens table of Embodiment 32 in text.md |
| f_3 | focal length | position 3 | 7.65 | mm | 0.0306 | printed | lens table of Embodiment 32 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
