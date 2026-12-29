# Zoom lens, 15 elements, 29 to 101.53 mm, f/3.5 to 4.6

- lens: US5528427A/embodiment-1
- source: US5528427A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.53
- f_number: 3.5 to 4.6
- half_field_deg: 36.7 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 29 to 101.53 mm at f/3.5 to 4.6, with a half field of 36.7 to
12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 36.7 | 1.91 | 15.46 | 2.2 | 6.97 | 38.029648 |
| 2 | 50 | not given | not given | 14.12 | 8.85 | 5.15 | 4.02 | 43.947648 |
| 3 | 101.53 | 4.6 | 12.05 | 29.26 | 2.13 | 7.88 | 1.29 | 50.809413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.573 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 50.509 | 5.7 | 1.6968 / 55.5 | element 2 |
| 3 | 233.318 | 0.12 | air |  |
| 4 | 45.952 | 4.8 | 1.713 / 53.8 | element 3 |
| 5 | 130.547 | d5 | air |  |
| 6 | 58.722 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 13.172 | 5.73 | air |  |
| 8 | -70.164 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 33.861 | 0.1 | air |  |
| 10 | 22.714 | 4.35 | 1.84666 / 23.9 | element 6 |
| 11 | -52.072 | 0.6 | air |  |
| 12 | -30.56 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 345.585 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 24.449 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 13.714 | 5.85 | 1.60311 / 60.7 | element 9 |
| 17 | -42.361 | 0.12 | air |  |
| 18 | 29.244 | 2.05 | 1.7725 / 49.6 | element 10 |
| 19 | 72.044 | d19 | air |  |
| 20 | -51.388 | 3.35 | 1.7552 / 27.5 | element 11 |
| 21 | -12.692 | 1.1 | 1.804 / 46.6 | element 12 |
| 22 | 87.855 | d22 | air |  |
| 23 | 214.12 | 5.45 | 1.48749 / 70.2 | element 13 |
| 24 | -17.471 | 0.12 | air |  |
| 25 | 70.487 | 2.6 | 1.6968 / 55.5 | element 14 |
| 26 | -89.327 | 3.04 | air |  |
| 27 | -18.092 | 1.4 | 1.84666 / 23.8 | element 15 |
| 28 | -58.272 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.53 | mm | 0.406 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
