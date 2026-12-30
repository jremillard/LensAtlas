# Zoom lens, 13 elements, 35.97 to 101.72 mm, f/4.4 to 4.8

- lens: US6124972A/example-11
- source: US6124972A
- example: Example 11, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.97 to 101.72
- f_number: 4.4 to 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 13 elements with spherical surfaces only. The focal length is 35.97 to 101.72 mm
at f/4.4 to 4.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 35.97 | 4.4 | not given | 2 | 19.5 | 9.3 | 40.093663 |
| 2 | 70 | not given | not given | 11.8 | 7.6 | 8.18 | 53.160622 |
| 3 | 101.72 | 4.8 | not given | 17.7 | 1.5 | 8.84 | 58.621427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.93 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 48.11 | 7.6 | 1.51633 / 64.2 | element 2 |
| 3 | -583.75 | 0.2 | air |  |
| 4 | 34.64 | 5.9 | 1.51633 / 64.2 | element 3 |
| 5 | 289.32 | d5 | air |  |
| 6 | 153.82 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 15.13 | 5.2 | air |  |
| 8 | -64.57 | 1.2 | 1.6968 / 55.5 | element 5 |
| 9 | 46.43 | 0.5 | air |  |
| 10 | 26.72 | 3.2 | 1.84666 / 23.8 | element 6 |
| 11 | 351.36 | 2 | air |  |
| 12 | -25.55 | 1.2 | 1.6968 / 55.5 | element 7 |
| 13 | -47.49 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 27.73 | 2.9 | 1.6968 / 55.5 | element 8 |
| 16 | -58.49 | 0.2 | air |  |
| 17 | 35.28 | 3.7 | 1.51633 / 64.2 | element 9 |
| 18 | -18.24 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 59.6 | d19 | air |  |
| 20 | -79.17 | 3 | 1.6968 / 55.5 | element 11 |
| 21 | -18.64 | 0.2 | air |  |
| 22 | 41.35 | 2.8 | 1.60311 / 60.7 | element 12 |
| 23 | -142.91 | 2 | air |  |
| 24 | -18.21 | 1.2 | 1.744 / 44.8 | element 13 |
| 25 | 279.13 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.97 | mm | 0.144 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 101.72 | mm | 0.407 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 21 is printed as -18.24 and taken as -18.64. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
