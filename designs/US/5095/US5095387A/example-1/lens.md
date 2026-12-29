# Zoom lens, 16 elements, 1 to 14.25 mm, f/1.4 to 2.4

- lens: US5095387A/example-1
- source: US5095387A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 14.25
- f_number: 1.4 to 2.4
- half_field_deg: 25.75 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 1 to 14.25 mm at f/1.4 to 2.4, with a half field of 25.75 to 1.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.75 | 0.19 | 6.88 | 0.31 | 0.832739 |
| 2 | 7 | not given | not given | 5.66 | 0.34 | 1.38 | 0.830046 |
| 3 | 14.25 | 2.4 | 1.95 | 6.5 | 0.77 | 0.11 | 0.841261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.281 | 0.318 | 1.80518 / 25.4 | element 1 |
| 2 | 7.5 | 1.09 | 1.62299 / 58.1 | element 2 |
| 3 | -22.338 | 0.022 | air |  |
| 4 | 6.806 | 0.511 | 1.6968 / 55.5 | element 3 |
| 5 | 17.451 | d5 | air |  |
| 6 | 21.6 | 0.147 | 1.834 / 37.2 | element 4 |
| 7 | 2.143 | 0.525 | air |  |
| 8 | -2.507 | 0.113 | 1.71299 / 53.8 | element 5 |
| 9 | 2.507 | 0.42 | 1.84666 / 23.9 | element 6 |
| 10 | -13.951 | d10 | air |  |
| 11 | -4.723 | 0.136 | 1.71999 / 50.3 | element 7 |
| 12 | 5.239 | 0.34 | 1.74077 / 27.8 | element 8 |
| 13 | -57.456 | d13 | air |  |
| 14 | 417.579 | 0.306 | 1.60311 / 60.7 | element 9 |
| 15 | -6.719 | 0.017 | air |  |
| 16 | -751.176 | 0.397 | 1.60311 / 60.7 | element 10 |
| 17 | -4.779 | 0.113 | air |  |
| 18 | infinity | 0.227 | air | stop |
| 19 | 4.419 | 0.659 | 1.60311 / 60.7 | element 11 |
| 20 | -6.396 | 0.096 | air |  |
| 21 | -4.374 | 0.17 | 1.80518 / 25.4 | element 12 |
| 22 | 8.803 | 0.017 | air |  |
| 23 | 2.575 | 0.625 | 1.63854 / 55.4 | element 13 |
| 24 | 26.985 | 1.819 | air |  |
| 25 | -9.851 | 0.102 | 1.834 / 37.2 | element 14 |
| 26 | 1.816 | 0.141 | air |  |
| 27 | 9.552 | 0.295 | 1.51633 / 64.1 | element 15 |
| 28 | -2.76 | 0.017 | air |  |
| 29 | 1.92 | 0.386 | 1.57845 / 41.5 | element 16 |
| 30 | -15.005 | 0.568 | air |  |
| 31 | infinity | 0.681 | 1.51633 / 64.1 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 14.25 | mm | 0.057 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
