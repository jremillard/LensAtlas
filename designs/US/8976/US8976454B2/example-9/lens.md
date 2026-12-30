# Projection lens, 18 elements, 10 to 16.4 mm, f/2.5

- lens: US8976454B2/example-9
- source: US8976454B2
- example: Example 9, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 16.4
- f_number: 2.5
- half_field_deg: 25.3 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Variable-magnification projection optical
system and projection display device". It has 18 elements with spherical surfaces only. The focal
length is 10 to 16.4 mm at f/2.5, with a half field of 25.3 to 16 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d13 | d15 | d21 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.5 | 25.3 | 21.6386 | 2.5044 | 11.7104 | 0.3897 | 0.003441 |
| 2 | 12.81 | 2.5 | not given | 12.3787 | 2.0625 | 9.3345 | 12.4674 | -0.009475 |
| 3 | 16.4 | 2.5 | 16 | 3.532 | 2.0484 | 5.714 | 24.9486 | -0.027255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.7511 | 3.7664 | 1.51633 / 64.14 | element 1 |
| 2 | -179.0013 | 0.1304 | air |  |
| 3 | 41.9573 | 1.0955 | 1.497 / 81.54 | element 2 |
| 4 | 17.5693 | 3.0706 | air |  |
| 5 | 73.2743 | 0.939 | 1.497 / 81.54 | element 3 |
| 6 | 22.62 | 4.2524 | air |  |
| 7 | -26.6171 | 0.7303 | 1.80518 / 25.42 | element 4 |
| 8 | 48.6226 | 2.9822 | air |  |
| 9 | -73.607 | 0.7971 | 1.48749 / 70.23 | element 5 |
| 10 | 62.6373 | 3.7971 | 1.8061 / 33.27 | element 6 |
| 11 | -27.1619 | d11 | air |  |
| 12 | -21.3014 | 0.8085 | 1.48749 / 70.23 | element 7 |
| 13 | 42.5918 | d13 | air |  |
| 14 | 55.207 | 6.9495 | 1.7859 / 44.2 | element 8 |
| 15 | -34.1978 | d15 | air |  |
| 16 | 199.8885 | 3.261 | 1.51633 / 64.14 | element 9 |
| 17 | -30.1092 | 0.1304 | air |  |
| 18 | -28.275 | 0.879 | 1.7552 / 27.51 | element 10 |
| 19 | -182.1918 | 3.4555 | air |  |
| 20 | 91.3653 | 3.2603 | 1.497 / 81.54 | element 11 |
| 21 | -43.7151 | d21 | air |  |
| 22 | infinity | 3.8397 | air | stop |
| 23 | -30.5677 | 0.5216 | 1.51633 / 64.14 | element 12 |
| 24 | 12.1529 | 0.1454 | air |  |
| 25 | 13.5053 | 3.2603 | 1.76182 / 26.52 | element 13 |
| 26 | 36.8959 | 10.1472 | air |  |
| 27 | 58.9625 | 3.2603 | 1.497 / 81.54 | element 14 |
| 28 | -13.6149 | 0.4719 | air |  |
| 29 | -14.8476 | 0.5112 | 1.834 / 37.16 | element 15 |
| 30 | 44.4103 | 0.2475 | air |  |
| 31 | 71.3901 | 3.2603 | 1.48749 / 70.23 | element 16 |
| 32 | -23.885 | 0.0783 | air |  |
| 33 | 46.3156 | 3.2603 | 1.497 / 81.54 | element 17 |
| 34 | -34.9073 | 0.2087 | air |  |
| 35 | 29.5036 | 3.2603 | 1.51633 / 64.14 | element 18 |
| 36 | -312.5146 | 5.7148 | air |  |
| 37 | infinity | 30.3856 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.7825 | 1.50847 / 61.19 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 12.81 | mm | 0.0512 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 16.4 | mm | 0.0656 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the glass of surface 16 is 64.14; LensAtlas had 64.1 before, because a
  digit was lost in reading. Text of the patent.
