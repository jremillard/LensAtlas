# Zoom projection lens, 17 elements, 10 to 20 mm

- lens: US8922905B2/example-2
- source: US8922905B2
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by FUJIFILM Corporation from the patent "Variable-magnification projection
optical system and projection display device". It has 17 elements with spherical surfaces only. The
focal length is 10 to 20 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d18 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | not given | not given | 3.0907 | 22.5705 | 1.2228 | 0.4818 | -0.000458 |
| 2 | 15.2 | not given | not given | 9.0744 | 15.3762 | 0.4707 | 2.4443 | -0.02511 |
| 3 | 20 | not given | not given | 12.0916 | 10.8374 | 0.2404 | 4.1963 | -0.060473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.2896 | 0.6749 | 1.71736 / 29.52 | element 1 |
| 2 | 22.0847 | 3.1883 | air |  |
| 3 | 26.3944 | 2.4328 | 1.618 / 63.33 | element 2 |
| 4 | 675.5693 | 0.0484 | air |  |
| 5 | 32.2166 | 2.3027 | 1.58913 / 61.14 | element 3 |
| 6 | -116.7746 | d6 | air |  |
| 7 | 32.3505 | 1.6067 | 1.62041 / 60.29 | element 4 |
| 8 | 11.4329 | 1.8893 | air |  |
| 9 | -27.2818 | 0.4177 | 1.51633 / 64.14 | element 5 |
| 10 | 11.2819 | 1.0293 | air |  |
| 11 | 12.8889 | 1.0451 | 1.80518 / 25.42 | element 6 |
| 12 | 22.932 | d12 | air |  |
| 13 | 34.4945 | 0.4177 | 1.80518 / 25.42 | element 7 |
| 14 | 16.8108 | 0.5868 | air |  |
| 15 | 40.2763 | 1.2209 | 1.7859 / 44.2 | element 8 |
| 16 | -53.5688 | d16 | air |  |
| 17 | 14.0663 | 2.3713 | 1.497 / 81.61 | element 9 |
| 18 | -28.5189 | d18 | air |  |
| 19 | -78.9052 | 0.3374 | 1.51742 / 52.43 | element 10 |
| 20 | 8.8124 | 0.0482 | air |  |
| 21 | 8.2458 | 1.8802 | 1.738 / 32.26 | element 11 |
| 22 | 20.2586 | 0.0481 | air |  |
| 23 | infinity | 8.2394 | air | stop |
| 24 | -10.9888 | 0.2571 | 1.51742 / 52.43 | element 12 |
| 25 | 10.7522 | 0.6816 | air |  |
| 26 | 173.3735 | 3.374 | 1.497 / 81.61 | element 13 |
| 27 | -5.6231 | 0.05 | air |  |
| 28 | -5.4848 | 0.6427 | 1.72 / 50.23 | element 14 |
| 29 | -17.1468 | 0.0482 | air |  |
| 30 | 69.5238 | 0.3535 | 1.8061 / 33.27 | element 15 |
| 31 | 14.6004 | 0.0095 | air |  |
| 32 | 14.7771 | 2.2005 | 1.497 / 81.61 | element 16 |
| 33 | -13.1125 | 0.1607 | air |  |
| 34 | 20.0189 | 2.5524 | 1.497 / 81.61 | element 17 |
| 35 | -13.081 | 3.4846 | air |  |
| 36 | infinity | 18.7177 | 1.51633 / 64.14 |  |
| 37 | infinity | 0.482 | 1.50847 / 61.19 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
