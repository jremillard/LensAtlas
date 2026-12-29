# Zoom lens, 9 elements, 39 to 83 mm, f/3.2 to 7

- lens: US5113287A/example-1
- source: US5113287A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 83
- f_number: 3.2 to 7
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with positive power front
lens group and negative power rear lens group". It has 9 elements with spherical surfaces only. The
focal length is 39 to 83 mm at f/3.2 to 7, with a half field of 29 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 |
|---|---|---|---|---|---|
| 1 | 39 | 3.2 | 29 | 14.34 | 7.264728 |
| 2 | 83 | 7 | not given | 3.76 | 49.261766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.88 | 2.16 | 1.68893 / 31.1 | element 1 |
| 2 | 52.26 | 1.92 | air |  |
| 3 | -19.53 | 5 | 1.834 / 37.2 | element 2 |
| 4 | 19.53 | 3.1 | 1.51633 / 64.1 | element 3 |
| 5 | -38.66 | 0.4 | air |  |
| 6 | 82.89 | 2.67 | 1.58913 / 61.2 | element 4 |
| 7 | -23.9 | 0.15 | air |  |
| 8 | 195.42 | 2.3 | 1.58913 / 61.2 | element 5 |
| 9 | -32.86 | d9 | air |  |
| 10 | -38.9 | 2.43 | 1.68893 / 31.1 | element 6 |
| 11 | -20.89 | 3.9 | air |  |
| 12 | -18.66 | 1.58 | 1.713 / 53.8 | element 7 |
| 13 | -83.12 | 2.35 | air |  |
| 14 | -21.99 | 1.3 | 1.713 / 53.8 | element 8 |
| 15 | -46.96 | 0.56 | air |  |
| 16 | -37 | 1.3 | 1.62299 / 58.2 | element 9 |
| 17 | -66.4 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 83 | mm | 0.332 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
