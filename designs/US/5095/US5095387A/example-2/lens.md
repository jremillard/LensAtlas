# Zoom lens, 16 elements, 1 to 14.25 mm, f/1.4 to 2.2

- lens: US5095387A/example-2
- source: US5095387A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 14.25
- f_number: 1.4 to 2.2
- half_field_deg: 27.1 to 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 1 to 14.25 mm at f/1.4 to 2.2, with a half field of 27.1 to 2.05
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
| 1 | 1 | 1.4 | 27.1 | 0.17 | 6.88 | 0.32 | 0.681983 |
| 2 | 7 | not given | not given | 5.58 | 0.42 | 1.36 | 0.687411 |
| 3 | 14.25 | 2.2 | 2.05 | 6.41 | 0.84 | 0.12 | 0.689751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.167 | 0.361 | 1.80518 / 25.4 | element 1 |
| 2 | 7.454 | 1.277 | 1.62299 / 58.1 | element 2 |
| 3 | -23.083 | 0.024 | air |  |
| 4 | 6.919 | 0.566 | 1.6968 / 55.5 | element 3 |
| 5 | 17.655 | d5 | air |  |
| 6 | 12.257 | 0.156 | 1.834 / 37.2 | element 4 |
| 7 | 2.102 | 0.593 | air |  |
| 8 | -2.503 | 0.12 | 1.71299 / 53.8 | element 5 |
| 9 | 2.503 | 0.457 | 1.84666 / 23.9 | element 6 |
| 10 | -20.82 | d10 | air |  |
| 11 | -4.574 | 0.144 | 1.71999 / 50.3 | element 7 |
| 12 | 5.379 | 0.349 | 1.74077 / 27.8 | element 8 |
| 13 | -42.424 | d13 | air |  |
| 14 | 196.11 | 0.325 | 1.60311 / 60.7 | element 9 |
| 15 | -6.643 | 0.018 | air |  |
| 16 | -86.24 | 0.433 | 1.56384 / 60.7 | element 10 |
| 17 | -4.423 | 0.12 | air |  |
| 18 | infinity | 0.241 | air | stop |
| 19 | 4.392 | 0.686 | 1.60311 / 60.7 | element 11 |
| 20 | -6.414 | 0.1 | air |  |
| 21 | -4.317 | 0.18 | 1.80518 / 25.4 | element 12 |
| 22 | 9.508 | 0.018 | air |  |
| 23 | 2.567 | 0.626 | 1.62299 / 58.1 | element 13 |
| 24 | 23.255 | 1.881 | air |  |
| 25 | -17.936 | 0.108 | 1.834 / 37.2 | element 14 |
| 26 | 1.754 | 0.116 | air |  |
| 27 | 5.109 | 0.289 | 1.51633 / 64.1 | element 15 |
| 28 | -3.264 | 0.018 | air |  |
| 29 | 2.048 | 0.373 | 1.60342 / 38 | element 16 |
| 30 | -32.184 | 0.602 | air |  |
| 31 | infinity | 0.722 | 1.51633 / 64.1 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 14.25 | mm | 0.057 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 25 is printed as 17.936 and taken as -17.936. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
