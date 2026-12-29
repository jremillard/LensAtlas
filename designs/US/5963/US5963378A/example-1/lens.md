# Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 2.13

- lens: US5963378A/example-1
- source: US5963378A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 2.13
- half_field_deg: 28.5 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 10 mm at f/1.65 to 2.13, with a half field of 28.5 to 3.1
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.5 | 0.15 | 4.31 | 2.05 | 0.719611 |
| 2 | 4.69 | not given | not given | 3.31 | 1.15 | 1.4 | 1.367971 |
| 3 | 10 | 2.13 | 3.1 | 4.2 | 0.26 | 2.05 | 0.726446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.304 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 5.169 | 0.95 | 1.603112 / 60.7 | element 2 |
| 3 | -33.966 | 0.03 | air |  |
| 4 | 4.381 | 0.56 | 1.712995 / 53.8 | element 3 |
| 5 | 11.713 | d5 | air |  |
| 6 | 6.932 | 0.1 | 1.882997 / 40.8 | element 4 |
| 7 | 1.184 | 0.46 | air |  |
| 8 | -2.573 | 0.1 | 1.882997 / 40.8 | element 5 |
| 9 | 5.649 | 0.13 | air |  |
| 10 | 3.439 | 0.42 | 1.84666 / 23.8 | element 6 |
| 11 | -3.091 | 0.04 | air |  |
| 12 | -2.453 | 0.12 | 1.804 / 46.6 | element 7 |
| 13 | -4.999 | d13 | air |  |
| 14 | infinity | 0.34 | air | stop |
| 15 | 6.451 | 0.14 | 1.603112 / 60.7 | element 8 |
| 16 | 3.203 | 0.47 | air |  |
| 17 | 4.027 | 1.03 | 1.60342 / 38 | element 9 |
| 18 | -2.134 | 0.15 | 1.834807 / 42.7 | element 10 |
| 19 | -5.089 | d19 | air |  |
| 20 | -4.597 | 0.42 | 1.51633 / 64.2 | element 11 |
| 21 | -3.121 | 0.03 | air |  |
| 22 | 7.105 | 0.15 | 1.84666 / 23.8 | element 12 |
| 23 | 2.504 | 0.69 | 1.48749 / 70.2 | element 13 |
| 24 | -12.109 | 0.03 | air |  |
| 25 | 3.316 | 0.56 | 1.496999 / 81.6 | element 14 |
| 26 | -35.722 | 0.68 | air |  |
| 27 | infinity | 0.51 | 1.51633 / 64.2 |  |
| 28 | infinity | 3.22 | 1.60342 / 38 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 4.69 | mm | 0.0188 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
