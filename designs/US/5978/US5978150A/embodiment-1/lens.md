# Zoom lens, 19 elements, 14.9 to 99.6 mm, f/2.1 to 3.8

- lens: US5978150A/embodiment-1
- source: US5978150A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 14.9 to 99.6
- f_number: 2.1 to 3.8
- half_field_deg: 20.26 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 14.9 to 99.6 mm at f/2.1 to 3.8, with a half field of 20.26 to
3.27 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2.1 | 20.26 | 0.588 | 44.655 | 0.671 | 7.824 | 39.982848 |
| 2 | not given | not given | not given | 4.399 | 38.761 | 2.996 | 7.583 | 39.80751 |
| 3 | not given | not given | not given | 10.075 | 28.267 | 9.435 | 5.961 | 39.033272 |
| 4 | not given | not given | not given | 12.85 | 22.912 | 12.284 | 5.692 | 38.290567 |
| 5 | not given | not given | not given | 16.868 | 13.146 | 19.912 | 3.811 | 34.994078 |
| 6 | 99.6 | 3.8 | 3.27 | 19.223 | 5.828 | 27.65 | 1.037 | 28.325313 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 51.04 | 1.8 | 1.80518 / 25.3 | element 1 |
| 4 | 29.5 | 7 | 1.6172 / 54 | element 2 |
| 5 | 106.17 | 0.2 | air |  |
| 6 | 35.274 | 4.8 | 1.67003 / 47.1 | element 3 |
| 7 | 119.648 | d7 | air |  |
| 8 | 55.472 | 1.3 | 1.713 / 53.9 | element 4 |
| 9 | 17.262 | 4 | air |  |
| 10 | 51.736 | 1 | 1.77279 / 49.5 | element 5 |
| 11 | 24.872 | 4 | air |  |
| 12 | -76.811 | 1 | 1.6516 / 58.5 | element 6 |
| 13 | 22.608 | 4 | 1.80384 / 33.9 | element 7 |
| 14 | 307.707 | d14 | air |  |
| 15 | 42.335 | 3.1 | 1.49782 / 82.5 | element 8 |
| 16 | -26 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -45.557 | 0.2 | air |  |
| 18 | 35 | 2 | 1.5168 / 64.1 | element 10 |
| 19 | 303.535 | d19 | air |  |
| 20 | 61.374 | 2.2 | 1.80518 / 25.3 | element 11 |
| 21 | -38 | 1 | 1.62041 / 60.1 | element 12 |
| 22 | 19 | 3.2 | air |  |
| 23 | -17.129 | 1 | 1.62041 / 60.1 | element 13 |
| 24 | 28 | 2.3 | 1.7552 / 27.6 | element 14 |
| 25 | 482.004 | d25 | air |  |
| 26 | -42.161 | 2 | 1.79631 / 40.9 | element 15 |
| 27 | -32.252 | 0.2 | air |  |
| 28 | -89.023 | 1 | 1.80518 / 25.3 | element 16 |
| 29 | 27.675 | 5 | 1.49782 / 82.5 | element 17 |
| 30 | -34.098 | 0.2 | air |  |
| 31 | 76.558 | 3.2 | 1.49782 / 82.5 | element 18 |
| 32 | -57.382 | 0.2 | air |  |
| 33 | 37.279 | 4.9 | 1.49782 / 82.5 | element 19 |
| 34 | -47.543 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 1 in text.md |
| f_6 | focal length | position 6 | 99.6 | mm | 0.398 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2 and 3 and 4 and 5.
