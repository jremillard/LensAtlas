# Zoom lens, 9 elements, 6.27 to 11.95 mm, f/3.91 to 3.96

- lens: US7106521B2/embodiment-3
- source: US7106521B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.27 to 11.95
- f_number: 3.91 to 3.96
- half_field_deg: 27.9 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera with the zoom lens". It
has 9 elements with spherical surfaces only. The focal length is 6.27 to 11.95 mm at f/3.91 to 3.96,
with a half field of 27.9 to 15.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.27 | 3.91 | 27.9 | 0.67 | 7.62 | 3.08 | 3.18 | 0.708456 |
| 2 | 8.48 | not given | not given | 3.91 | 4.37 | 2.6 | 3.67 | 0.701967 |
| 3 | 11.95 | 3.96 | 15.55 | 7.16 | 1.13 | 2.21 | 4.05 | 0.708271 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.387 | 0.7 | 1.84666 / 23.9 | element 1 |
| 2 | 11.546 | 2.84 | 1.804 / 46.6 | element 2 |
| 3 | 56.143 | d3 | air |  |
| 4 | 36.35 | 0.5 | 1.84666 / 23.9 | element 3 |
| 5 | 4.652 | 2.24 | air |  |
| 6 | -10.299 | 0.5 | 1.51633 / 64.1 | element 4 |
| 7 | 6.292 | 2.37 | 1.84666 / 23.9 | element 5 |
| 8 | -37.952 | d8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 6.183 | 1.5 | 1.883 / 40.8 | element 6 |
| 11 | -38.045 | 0.31 | air |  |
| 12 | 7.826 | 1.49 | 1.60562 / 43.7 | element 7 |
| 13 | -4.029 | 1.27 | 1.84666 / 23.9 | element 8 |
| 14 | 4 | d14 | air |  |
| 15 | 24.927 | 1.66 | 1.883 / 40.8 | element 9 |
| 16 | -10.044 | d16 | air |  |
| 17 | infinity | 2.21 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.27 | mm | 0.0251 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.48 | mm | 0.0339 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 11.95 | mm | 0.0478 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
