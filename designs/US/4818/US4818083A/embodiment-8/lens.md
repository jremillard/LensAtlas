# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7

- lens: US4818083A/embodiment-8
- source: US4818083A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 32.772 | 27.473 | 3.607 | 6.668061 |
| 2 | 29 | not given | not given | 19.71 | 14.062 | 24.446 | 6.634 | 6.429767 |
| 3 | 72 | 1.7 | not given | 32.772 | 1 | 28.08 | 3 | 5.033184 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.7233 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 59.3632 | 5.08 | air |  |
| 3 | 60.4104 | 7.1 | 1.60311 / 60.7 | element 2 |
| 4 | -195.3134 | 0.15 | air |  |
| 5 | 42.4112 | 4.9 | 1.6968 / 55.52 | element 3 |
| 6 | 126.825 | d6 | air |  |
| 7 | 74.3595 | 1 | 1.834 / 37.16 | element 4 |
| 8 | 16.6897 | 6.9 | air |  |
| 9 | -21.4114 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 26.0921 | 3.9 | 1.84666 / 23.78 | element 6 |
| 11 | -132.3403 | d11 | air |  |
| 12 | 1504.2944 | 2.5 | 1.834 / 37.16 | element 7 |
| 13 | -64.568 | 0.15 | air |  |
| 14 | 65.3163 | 3 | 1.7725 / 49.66 | element 8 |
| 15 | -152.087 | 1.3 | air |  |
| 16 | -44.1309 | 1.2 | 1.84666 / 23.78 | element 9 |
| 17 | -299.795 | 1.7 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 403.8921 | 3.3 | 1.7725 / 49.66 | element 10 |
| 20 | -47.6736 | 0.15 | air |  |
| 21 | 33.1981 | 6.3 | 1.6968 / 55.52 | element 11 |
| 22 | -31.7379 | 1.2 | 1.84666 / 23.78 | element 12 |
| 23 | 3541.3418 | d23 | air |  |
| 24 | infinity | 14 | 1.51633 / 64.15 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 6 | 1.51633 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.116 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the thickness of surface 2 is printed as 0.08 and taken as 5.08. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
