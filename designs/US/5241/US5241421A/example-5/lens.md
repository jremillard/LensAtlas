# Zoom lens, 13 elements, 72 to 204.85 mm, f/3.6 to 4.6

- lens: US5241421A/example-5
- source: US5241421A
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 204.85
- f_number: 3.6 to 4.6
- half_field_deg: 16.7 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 72 to 204.85 mm at f/3.6 to 4.6, with a half field of 16.7 to 6
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 3.6 | 16.7 | 6.27 | 28.41 | 2.94 | 18.5 | 45.887782 |
| 2 | 137.86 | not given | not given | 38.43 | 13.38 | 17.97 | 11.01 | 53.360072 |
| 3 | 204.85 | 4.6 | 6 | 54.27 | 7.63 | 23.72 | 2.16 | 62.210519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.746 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 80.776 | 8 | 1.51633 / 64.1 | element 2 |
| 3 | -181.801 | 0.2 | air |  |
| 4 | 58.737 | 5 | 1.48749 / 70.2 | element 3 |
| 5 | 106.831 | d5 | air |  |
| 6 | -71.701 | 2 | 1.804 / 46.6 | element 4 |
| 7 | 29.328 | 2.5 | air |  |
| 8 | 35.322 | 3.8 | 1.84666 / 23.9 | element 5 |
| 9 | 149.997 | d9 | air |  |
| 10 | infinity | 5 | air | stop |
| 11 | -35.7 | 1.8 | 1.834 / 37.2 | element 6 |
| 12 | -595.193 | 0.5 | air |  |
| 13 | -318.232 | 5 | 1.48749 / 70.2 | element 7 |
| 14 | -30.632 | 0.2 | air |  |
| 15 | 171.816 | 5.5 | 1.51112 / 60.5 | element 8 |
| 16 | -40.947 | d16 | air |  |
| 17 | 42.424 | 7.3 | 1.48749 / 70.2 | element 9 |
| 18 | -42.424 | 1.6 | 1.834 / 37.2 | element 10 |
| 19 | -252.465 | 0.2 | air |  |
| 20 | 89.59 | 3 | 1.51633 / 64.1 | element 11 |
| 21 | -248.663 | d21 | air |  |
| 22 | -273.03 | 2.5 | 1.80518 / 25.4 | element 12 |
| 23 | -52.74 | 1.2 | air |  |
| 24 | -51.122 | 1.8 | 1.7725 / 49.6 | element 13 |
| 25 | 39.659 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 137.86 | mm | 0.551 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 204.85 | mm | 0.819 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
