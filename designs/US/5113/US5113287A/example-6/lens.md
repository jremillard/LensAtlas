# Zoom lens, 9 elements, 43.53 to 101.43 mm, f/3.63 to 8.48

- lens: US5113287A/example-6
- source: US5113287A
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 43.53 to 101.43
- f_number: 3.63 to 8.48
- half_field_deg: 26.45 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with positive power front
lens group and negative power rear lens group". It has 9 elements with spherical surfaces only. The
focal length is 43.53 to 101.43 mm at f/3.63 to 8.48, with a half field of 26.45 to 12.05 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 |
|---|---|---|---|---|---|
| 1 | 43.53 | 3.63 | 26.45 | 11.16 | 10.580465 |
| 2 | 78.27 | not given | not given | 4.3 | 39.375348 |
| 3 | 101.43 | 8.48 | 12.05 | 2.33 | 58.666475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.59 | 2.2 | 1.64769 / 33.8 | element 1 |
| 2 | 56.61 | 2.09 | air |  |
| 3 | -19.53 | 5 | 1.834 / 37.2 | element 2 |
| 4 | 19.53 | 3.1 | 1.51633 / 64.1 | element 3 |
| 5 | -38.66 | 0.4 | air |  |
| 6 | 82.89 | 2.67 | 1.58913 / 61.2 | element 4 |
| 7 | -23.9 | 0.15 | air |  |
| 8 | 195.42 | 2.3 | 1.58913 / 61.2 | element 5 |
| 9 | -32.86 | 1.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -64.97 | 2.93 | 1.68893 / 31.1 | element 6 |
| 12 | -21.33 | 0.56 | air |  |
| 13 | -41.2 | 1.1 | 1.6968 / 55.5 | element 7 |
| 14 | -131.22 | 2.59 | air |  |
| 15 | -21.47 | 1.5 | 1.6968 / 55.5 | element 8 |
| 16 | -66.78 | 3.86 | air |  |
| 17 | -15.82 | 1.3 | 1.7725 / 49.6 | element 9 |
| 18 | -44.23 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 43.53 | mm | 0.174 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 78.27 | mm | 0.313 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 101.43 | mm | 0.406 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
