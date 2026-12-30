# Zoom lens, 14 elements, 7.72 to 71.98 mm, f/1.2 to 1.5

- lens: US5223979A/example-2
- source: US5223979A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 71.98
- f_number: 1.2 to 1.5
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 7.72 to 71.98 mm at f/1.2 to 1.5, with a half field of
27.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 7.72 | 1.2 | 27.6 | 0.9 | 41.5 | 0.6 | 10.379433 |
| 2 | 22 | not given | not given | 24.1 | 12.5 | 6.3 | 10.404312 |
| 3 | 71.98 | 1.5 | not given | 37.7 | 3.8 | 1.5 | 10.414038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.955 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 44.342 | 10.99 | 1.6968 / 55.5 | element 2 |
| 3 | -3284.049 | 0.1 | air |  |
| 4 | 46.953 | 5.49 | 1.7725 / 49.6 | element 3 |
| 5 | 126.84 | d5 | air |  |
| 6 | 55.083 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 10.379 | 5.7 | air |  |
| 8 | -23.5121 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 43.897 | 0.1 | air |  |
| 10 | 24.986 | 3.08 | 1.846661 / 23.8 | element 6 |
| 11 | -190.687 | d11 | air |  |
| 12 | -27.911 | 1.2 | 1.696801 / 55.5 | element 7 |
| 13 | -126.183 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 4 | air |  |
| 16 | 475.696 | 5 | 1.6968 / 55.5 | element 8 |
| 17 | -31.3361 | 0.1 | air |  |
| 18 | 36.543 | 4.64 | 1.51633 / 64.1 | element 9 |
| 19 | -275.7011 | 0.1 | air |  |
| 20 | 31.506 | 4.03 | 1.58913 / 61.2 | element 10 |
| 21 | 227.0991 | 3.34 | air |  |
| 22 | -36.229 | 1.2 | 1.84666 / 23.9 | element 11 |
| 23 | 7990.647 | 9.8 | air |  |
| 24 | 39.196 | 4.27 | 1.56883 / 56.3 | element 12 |
| 25 | -45.831 | 0.1 | air |  |
| 26 | 17.342 | 1.2 | 1.84666 / 23.9 | element 13 |
| 27 | 11.399 | 4.93 | air |  |
| 28 | 16.022 | 3.55 | 1.48749 / 70.2 | element 14 |
| 29 | -2111.776 | 1 | air |  |
| 30 | infinity | 4.7 | 1.49782 / 66.8 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 71.98 | mm | 0.288 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 22 is printed as 36.229 and taken as -36.229. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
