# Zoom lens, 11 elements, 12 to 29 mm, f/1.2 to 1.4

- lens: US4818083A/claim-15
- source: US4818083A
- example: Claim 15, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12 to 29
- f_number: 1.2 to 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements with spherical surfaces only. The focal length is 12 to 29 mm at f/1.2 to 1.4. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 40.808 | 22.376 | 4.181 | 6.721603 |
| 2 | 29 | 1.4 | not given | 23.87 | 17.938 | 20.186 | 6.371 | 7.045033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.7468 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 65.8749 | 9.9 | 1.60311 / 60.7 | element 2 |
| 3 | -184.0637 | 0.15 | air |  |
| 4 | 48.6323 | 5.2 | 1.6968 / 55.52 | element 3 |
| 5 | 101.2168 | d5 | air |  |
| 6 | 57.6084 | 1 | 1.7725 / 49.66 | element 4 |
| 7 | 18.9625 | 7.3 | air |  |
| 8 | -24.963 | 1 | 1.6779 / 55.33 | element 5 |
| 9 | 28.185 | 4 | 1.84666 / 23.78 | element 6 |
| 10 | -460.275 | d10 | air |  |
| 11 | 1399.3348 | 4.2 | 1.7725 / 49.66 | element 7 |
| 12 | -29.801 | 1.1 | air |  |
| 13 | -22.4006 | 1.2 | 1.85666 / 23.78 | element 8 |
| 14 | -39.0155 | 1.5 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 355.6424 | 3.8 | 1.7725 / 49.66 | element 9 |
| 17 | -43.8189 | 0.15 | air |  |
| 18 | 41.1951 | 6.8 | 1.6968 / 55.52 | element 10 |
| 19 | -29.4069 | 1.2 | 1.84666 / 23.78 | element 11 |
| 20 | -238.5031 | d20 | air |  |
| 21 | infinity | 14 | 1.51633 / 64.15 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 6 | 1.51633 / 64.15 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | lens table of Claim 15 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.116 | printed | lens table of Claim 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 10 is printed as -260.275 and taken as -460.275. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
