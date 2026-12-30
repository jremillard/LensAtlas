# Zoom lens, 13 elements, 4.74 to 108.97 mm, f/1.67 to 3.57

- lens: US8670186B2/example-2
- source: US8670186B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.74 to 108.97
- f_number: 1.67 to 3.57
- half_field_deg: 31.8 to 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 4.74 to 108.97 mm at f/1.67 to 3.57, with a
half field of 31.8 to 1.65 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.74 | 1.67 | 31.8 | 0.65 | 23.53 | 7.45 | 11.09 |
| 2 | 108.97 | 3.57 | 1.65 | 22.69 | 1.49 | 15.56 | 2.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.7183 | 1.3 | 1.94595 / 18 | element 1 |
| 2 | 29.5628 | 5.56 | 1.43875 / 94.9 | element 2 |
| 3 | 123.0603 | 0.1 | air |  |
| 4 | 40.969 | 4 | 1.497 / 81.5 | element 3 |
| 5 | 285.6443 | 0.1 | air |  |
| 6 | 26.694 | 3.35 | 1.7859 / 44.2 | element 4 |
| 7 | 62.389 | d7 | air |  |
| 8 | 33.4931 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 5.4921 | 3.5 | air |  |
| 10 | -41.8878 | 0.61 | 1.90366 / 31.3 | element 6 |
| 11 | 7.3502 | 3.05 | 1.92286 / 18.9 | element 7 |
| 12 | infinity | 0.1 | air |  |
| 13 | 35 | 1.1 | 1.53389 / 56 | element 8, asphere |
| 14 | 43.7705 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 10.7291 | 3 | 1.864 / 40.6 | element 9, asphere |
| 17 | 23.7647 | 0.94 | air | asphere |
| 18 | 8.8377 | 0.6 | 1.92286 / 20.9 | element 10 |
| 19 | 6.7933 | d19 | air |  |
| 20 | 25.0987 | 2.4 | 1.497 / 81.5 | element 11 |
| 21 | -15.717 | 0.68 | air |  |
| 22 | -9.0407 | 0.55 | 1.92286 / 18.9 | element 12 |
| 23 | -13.6351 | 0.1 | air |  |
| 24 | 134.0522 | 2 | 1.62299 / 58.2 | element 13 |
| 25 | -13.7779 | d25 | air |  |
| 26 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 27 | infinity | 2.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.2661435 | -5.5783791E-03 | 1.8502951E-02 | -8.380878E-02 | 2.2883906E-01 | -4.0828549E-01 | 5.0957718E-01 | -4.63994E-01 |
| 14 | 0.1819002 | -3.8851571E-03 | 4.8333654E-04 | 2.5146645E-05 | -7.7664992E-06 | -2.0432233E-06 | -3.4832048E-07 | -2.5233303E-08 |
| 16 | -0.1247221 | 1.4738144E-04 | -2.0058097E-05 | -8.4030926E-07 | -1.466127E-06 | -1.8252083E-07 | -5.1516039E-08 | 4.7515248E-09 |
| 17 | -0.0023472 | 1.9404025E-04 | 3.846335E-05 | -5.7762955E-06 | -4.9187995E-06 | 2.6211017E-07 | -1.0097436E-07 | -2.5908759E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 3.1667363E-01 | -1.648069E-01 | 6.6048569E-02 | -2.0454941E-02 | 4.8821794E-03 | -8.8938937E-04 | 1.2134201E-04 |
| 14 | 2.4372757E-08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | -1.5849431E-09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 3.607792E-09 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | -1.1997289E-05 | 8.1144363E-07 | -3.3572686E-08 | 6.40642E-10 |
| 14 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.74 | mm | 0.019 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 108.97 | mm | 0.436 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
