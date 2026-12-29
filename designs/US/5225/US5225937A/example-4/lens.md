# Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7

- lens: US5225937A/example-4
- source: US5225937A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.5
- f_number: 2.07 to 2.7
- half_field_deg: 25.4 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.5 mm at f/2.07 to 2.7, with a half field of 25.4 to 3.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.07 | 25.4 | 0.12 | 2.09 | 0.18 | 0.68387 |
| 2 | 2.5 | not given | not given | 1.2 | 0.66 | 0.52 | 0.699929 |
| 3 | 7.5 | 2.7 | 3.65 | 1.92 | 0.35 | 0.12 | 0.684135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.458 | 0.1582 | 1.80518 / 25.4 | element 1 |
| 2 | 2.982 | 0.6893 | 1.51633 / 64.1 | element 2 |
| 3 | -7.265 | 0.0226 | air |  |
| 4 | 2.464 | 0.3955 | 1.6968 / 55.5 | element 3 |
| 5 | 8.512 | d5 | air |  |
| 6 | 8.147 | 0.0791 | 1.7725 / 49.6 | element 4 |
| 7 | 0.986 | 0.3181 | air |  |
| 8 | -1.208 | 0.0791 | 1.6968 / 55.5 | element 5 |
| 9 | 1.208 | 0.3051 | 1.84666 / 23.9 | element 6 |
| 10 | 22.233 | d10 | air |  |
| 11 | -2.262 | 0.0904 | 1.6968 / 55.5 | element 7 |
| 12 | -17.044 | d12 | air |  |
| 13 | 7.056 | 0.3503 | 1.65844 / 50.9 | element 8 |
| 14 | -2.043 | 0.1695 | air |  |
| 15 | infinity | 0.226 | air | stop |
| 16 | 3.044 | 0.3164 | 1.62374 / 47.1 | element 9 |
| 17 | -5.888 | 0.1099 | air |  |
| 18 | -2.097 | 0.1017 | 1.84666 / 23.9 | element 10 |
| 19 | -35.931 | 0.0169 | air |  |
| 20 | 2.53 | 0.2938 | 1.63854 / 55.4 | element 11 |
| 21 | -7.62 | 1.5569 | air |  |
| 22 | 120.444 | 0.0791 | 1.834 / 37.2 | element 12 |
| 23 | 1.335 | 0.0814 | air |  |
| 24 | 3.688 | 0.2147 | 1.51633 / 64.1 | element 13 |
| 25 | -2.804 | 0.0169 | air |  |
| 26 | 1.31 | 0.3051 | 1.53172 / 48.9 | element 14 |
| 27 | -405.406 | 0.565 | air |  |
| 28 | infinity | 0.678 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 7.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
