# Zoom projection lens, 13 elements, 100 to 129.3 mm, f/1.8 to 2.1

- lens: US6285509B1/example-1
- source: US6285509B1
- example: Example 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 129.3
- f_number: 1.8 to 2.1
- half_field_deg: 27.5 to 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus
having the same". It has 13 elements with spherical surfaces only. The focal length is 100 to 129.3
mm at f/1.8 to 2.1, with a half field of 27.5 to 21.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 1.8 | 27.5 | 34.64 | 42.21 | 27.65 | 3.02 | 29.045487 |
| 2 | 113.61 | not given | not given | 20.45 | 50.54 | 22.84 | 13.68 | 29.047651 |
| 3 | 129.3 | 2.1 | 21.8 | 9.16 | 61.65 | 14.98 | 21.73 | 29.047295 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 257.877 | 21.15 | 1.51633 / 64.1 | element 1 |
| 2 | -916.765 | 0.6 | air |  |
| 3 | 173.203 | 6.63 | 1.51633 / 64.1 | element 2 |
| 4 | 76.58 | 32.14 | air |  |
| 5 | -146.753 | 6.03 | 1.51633 / 64.1 | element 3 |
| 6 | 100.187 | 22.59 | air |  |
| 7 | 136.079 | 9.05 | 1.80518 / 25.4 | element 4 |
| 8 | 226.085 | d8 | air |  |
| 9 | 458.458 | 8.52 | 1.7725 / 49.6 | element 5 |
| 10 | -458.585 | 11.97 | air |  |
| 11 | 230.66 | 20.02 | 1.6968 / 55.5 | element 6 |
| 12 | -92.414 | 4.22 | 1.80518 / 25.4 | element 7 |
| 13 | -204.747 | d13 | air | stop |
| 14 | -117.639 | 3.92 | 1.51633 / 64.1 | element 8 |
| 15 | 117.639 | 9.65 | 1.80518 / 25.4 | element 9 |
| 16 | 145.223 | d16 | air |  |
| 17 | -443.581 | 31.26 | 1.6968 / 55.5 | element 10 |
| 18 | -64.074 | 6.03 | 1.80518 / 25.4 | element 11 |
| 19 | -131.339 | 0.6 | air |  |
| 20 | 2090.52 | 16.52 | 1.60311 / 60.6 | element 12 |
| 21 | -220.342 | d21 | air |  |
| 22 | 186.134 | 18.37 | 1.60311 / 60.6 | element 13 |
| 23 | -4345.838 | 20.25 | air |  |
| 24 | infinity | 96.48 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 113.61 | mm | 0.454 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 129.3 | mm | 0.517 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
