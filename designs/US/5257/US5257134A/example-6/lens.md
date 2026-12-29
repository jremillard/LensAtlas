# Zoom lens, 12 elements, 106.8 to 202.92 mm, f/4.5

- lens: US5257134A/example-6
- source: US5257134A
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 106.8 to 202.92
- f_number: 4.5
- half_field_deg: 19.9 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 106.8 to 202.92 mm at f/4.5, with a half field of 19.9 to 10.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 |
|---|---|---|---|---|---|---|
| 1 | 106.8 | 4.5 | 19.9 | 1.72 | 31.01 | 197.328596 |
| 2 | 149.52 | 4.5 | not given | 11.85 | 18.55 | 199.677453 |
| 3 | 202.92 | 4.5 | 10.3 | 17.5 | 3.39 | 209.199216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.52 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 61.21 | 8.09 | 1.51633 / 64.1 | element 2 |
| 3 | -341.36 | 0.2 | air |  |
| 4 | 54.33 | 6.5 | 1.51633 / 64.1 | element 3 |
| 5 | 1355.13 | d5 | air |  |
| 6 | 536.64 | 1.8 | 1.6968 / 55.5 | element 4 |
| 7 | 31 | 5.5 | air |  |
| 8 | -127.56 | 1.6 | 1.6968 / 55.5 | element 5 |
| 9 | 62.5 | 1.04 | air |  |
| 10 | 50.24 | 4.86 | 1.84666 / 23.9 | element 6 |
| 11 | -814.75 | 6.34 | air |  |
| 12 | -55.6 | 1.8 | 1.6968 / 55.5 | element 7 |
| 13 | -164.52 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 157.91 | 6.24 | 1.51633 / 64.1 | element 8 |
| 16 | -109.09 | 4.69 | air |  |
| 17 | -40.36 | 2 | 1.834 / 37.2 | element 9 |
| 18 | -48.53 | 26.9 | air |  |
| 19 | -187.9 | 2.7 | 1.84666 / 23.9 | element 10 |
| 20 | 327.82 | 1.54 | air |  |
| 21 | -2060.37 | 8.58 | 1.51633 / 64.1 | element 11 |
| 22 | -59.27 | 0.2 | air |  |
| 23 | 203.82 | 7.57 | 1.51633 / 64.1 | element 12 |
| 24 | -132.46 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106.8 | mm | 0.427 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 149.52 | mm | 0.598 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 202.92 | mm | 0.812 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
