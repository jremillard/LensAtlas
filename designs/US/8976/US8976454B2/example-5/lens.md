# Projection lens, 18 elements, 10 to 15.16 mm, f/2.48

- lens: US8976454B2/example-5
- source: US8976454B2
- example: Example 5, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 15.16
- f_number: 2.48
- half_field_deg: 31.4 to 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Variable-magnification projection optical
system and projection display device". It has 18 elements with spherical surfaces only. The focal
length is 10 to 15.16 mm at f/2.48, with a half field of 31.4 to 21.7 degrees. The table gives 3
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
| 1 | 10 | 2.48 | 31.4 | 20.2354 | 2.4923 | 22.6972 | 1.2114 | 0.000059 |
| 2 | 12.31 | 2.48 | not given | 11.3766 | 4.522 | 18.0744 | 12.6634 | -0.008258 |
| 3 | 15.16 | 2.48 | 21.7 | 1.8835 | 6.8056 | 14.2808 | 23.6666 | -0.020883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.5017 | 4.2988 | 1.51633 / 64.14 | element 1 |
| 2 | 187.0723 | 0.1514 | air |  |
| 3 | 32.2705 | 1.272 | 1.713 / 53.87 | element 2 |
| 4 | 18.2209 | 4.4855 | air |  |
| 5 | 87.7631 | 1.1508 | 1.618 / 63.33 | element 3 |
| 6 | 22.7541 | 3.2552 | air |  |
| 7 | -1364.2849 | 0.9691 | 1.80518 / 25.42 | element 4 |
| 8 | 32.888 | 4.8142 | air |  |
| 9 | -43.8508 | 1.1508 | 1.62299 / 58.16 | element 5 |
| 10 | 41.3549 | 4.2464 | 1.7859 / 44.2 | element 6 |
| 11 | -36.7718 | d11 | air |  |
| 12 | -41.2529 | 0.9389 | 1.497 / 81.54 | element 7 |
| 13 | 36.1369 | d13 | air |  |
| 14 | 4148.8695 | 2.0172 | 1.56732 / 42.82 | element 8 |
| 15 | -37.4794 | d15 | air |  |
| 16 | 44.8317 | 3.5723 | 1.48749 / 70.23 | element 9 |
| 17 | -40.0222 | 0.1514 | air |  |
| 18 | -82.5462 | 1.0206 | 1.64769 / 33.79 | element 10 |
| 19 | 27.8924 | 0.1514 | air |  |
| 20 | 29.9056 | 3.4766 | 1.63854 / 55.38 | element 11 |
| 21 | -96.4925 | d21 | air |  |
| 22 | -131.4182 | 0.7571 | 1.618 / 63.33 | element 12 |
| 23 | 23.6253 | 1.2899 | air |  |
| 24 | infinity | 1.5969 | air | stop |
| 25 | 28.3701 | 2.2272 | 1.71736 / 29.52 | element 13 |
| 26 | -119.3088 | 22.2961 | air |  |
| 27 | 28.769 | 0.7571 | 1.8061 / 40.92 | element 14 |
| 28 | 19.4916 | 0.89 | air |  |
| 29 | 36.2914 | 3.2853 | 1.497 / 81.54 | element 15 |
| 30 | -25.3192 | 1.6682 | air |  |
| 31 | -18.613 | 0.7571 | 1.834 / 37.16 | element 16 |
| 32 | 32.7187 | 0.1514 | air |  |
| 33 | 37.2398 | 3.6659 | 1.497 / 81.54 | element 17 |
| 34 | -26.7447 | 0.3029 | air |  |
| 35 | 36.8106 | 4.6967 | 1.497 / 81.54 | element 18 |
| 36 | -21.8 | 6.4799 | air |  |
| 37 | infinity | 35.2824 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.9086 | 1.50847 / 61.19 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.31 | mm | 0.0492 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.16 | mm | 0.0606 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the thickness of surface 17 is 0.1514; LensAtlas had 0.151 before,
  because a digit was lost in reading. Text of the patent.
