# Projection lens, 18 elements, 10 to 15.16 mm, f/2.5

- lens: US8976454B2/example-7
- source: US8976454B2
- example: Example 7, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 15.16
- f_number: 2.5
- half_field_deg: 31.1 to 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Variable-magnification projection optical
system and projection display device". It has 18 elements with spherical surfaces only. The focal
length is 10 to 15.16 mm at f/2.5, with a half field of 31.1 to 21.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d13 | d15 | d21 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.5 | 31.1 | 23.5793 | 2.7621 | 14.3148 | 1.1958 | -0.00115 |
| 2 | 13.2 | 2.5 | not given | 9.2258 | 7.3108 | 7.905 | 17.4104 | -0.01373 |
| 3 | 15.16 | 2.5 | 21.5 | 1.0456 | 8.6182 | 6.8364 | 25.3518 | -0.022954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7791 | 4.5573 | 1.48749 / 70.23 | element 1 |
| 2 | 216.2678 | 0.1497 | air |  |
| 3 | 33.0429 | 1.2576 | 1.618 / 63.33 | element 2 |
| 4 | 15.871 | 5.2943 | air |  |
| 5 | 167.7705 | 1.0779 | 1.618 / 63.33 | element 3 |
| 6 | 18.2551 | 4.6726 | air |  |
| 7 | -48.459 | 0.8384 | 1.7725 / 49.6 | element 4 |
| 8 | 36.4235 | 1.64133 | air |  |
| 9 | 27.0783 | 1.1438 | 1.80518 / 25.42 | element 5 |
| 10 | 18.4794 | 7.7009 | 1.56732 / 42.82 | element 6 |
| 11 | -27.8512 | d11 | air |  |
| 12 | -31.5151 | 0.9282 | 1.56384 / 60.67 | element 7 |
| 13 | 69.1095 | d13 | air |  |
| 14 | -46.9436 | 2.1153 | 1.51742 / 52.43 | element 8 |
| 15 | -31.6058 | d15 | air |  |
| 16 | 56.6095 | 3.172 | 1.497 / 81.61 | element 9 |
| 17 | -49.1548 | 0.1465 | air |  |
| 18 | 88.8389 | 1.0091 | 1.7552 / 27.51 | element 10 |
| 19 | 28.6964 | 0.0984 | air |  |
| 20 | 30.0492 | 3.071 | 1.7432 / 49.34 | element 11 |
| 21 | 1044.9703 | d21 | air |  |
| 22 | 99.8123 | 0.7486 | 1.48749 / 70.23 | element 12 |
| 23 | 20.9293 | 1.3722 | air |  |
| 24 | infinity | 7.3986 | air | stop |
| 25 | 25.4958 | 2.2186 | 1.69895 / 30.13 | element 13 |
| 26 | 918.1326 | 14.2754 | air |  |
| 27 | 26.8003 | 0.5988 | 1.48749 / 70.23 | element 14 |
| 28 | 13.2243 | 4.0701 | air |  |
| 29 | 45.8951 | 4.4895 | 1.497 / 81.61 | element 15 |
| 30 | -13.7727 | 0.2782 | air |  |
| 31 | -12.678 | 0.5869 | 1.834 / 37.16 | element 16 |
| 32 | 34.9578 | 0.4349 | air |  |
| 33 | 53.7178 | 2.9066 | 1.497 / 81.61 | element 17 |
| 34 | -27.123 | 0.0899 | air |  |
| 35 | 47.0731 | 5.017 | 1.497 / 81.61 | element 18 |
| 36 | -16.0495 | 6.3175 | air |  |
| 37 | infinity | 34.8824 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.8983 | 1.50847 / 61.19 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 13.2 | mm | 0.0528 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 15.16 | mm | 0.0606 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the thickness of surface 12 is 0.9282; LensAtlas had 0.928 before,
  because a digit was lost in reading. Text of the patent.
- Corrected on 2026-12-30: the thickness of surface 14 is 2.1153; LensAtlas had 2.115 before,
  because a digit was lost in reading. Text of the patent.
