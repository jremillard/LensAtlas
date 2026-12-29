# Zoom lens, 16 elements, 35.752 to 101.449 mm, f/3.6

- lens: US5583701A/example-9
- source: US5583701A
- example: Example 9, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.752 to 101.449
- f_number: 3.6
- half_field_deg: 31.18 to 12.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 35.752 to 101.449 mm at f/3.6, with a half field of 31.18
to 12.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.752 | 3.6 | 31.18 | 1.238 | 12.007 | 12.741 | 0.55 | 41.256854 |
| 2 | 58.575 | 3.6 | 20.27 | 8.371 | 6.705 | 6.219 | 17.32 | 41.256489 |
| 3 | 101.449 | 3.6 | 12.04 | 17.599 | 0.755 | 0.65 | 28.607 | 41.255184 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.7548 | 1.3767 | 1.80518 / 25.43 | element 1 |
| 2 | 59.0165 | 8.063 | 1.6968 / 56.49 | element 2 |
| 3 | -275.5833 | 0.1 | air |  |
| 4 | 40.1633 | 4.8802 | 1.497 / 81.61 | element 3 |
| 5 | 152.428 | d5 | air |  |
| 6 | 70.6387 | 1.042 | 1.863 / 41.53 | element 4 |
| 7 | 21.1892 | 4.022 | air |  |
| 8 | -1550.4041 | 1.0408 | 1.755 / 52.33 | element 5 |
| 9 | 41.1748 | 0.0714 | air |  |
| 10 | 25.4275 | 2.4934 | 1.84666 / 23.78 | element 6, asphere |
| 11 | 59.4228 | 2.8518 | air |  |
| 12 | -33.4219 | 0.95 | 1.691 / 54.84 | element 7 |
| 13 | 40.9927 | 0.1 | air |  |
| 14 | 43.1288 | 1.923 | 1.84666 / 23.78 | element 8 |
| 15 | 213.8119 | d15 | air |  |
| 16 | infinity | 0.355 | air | stop |
| 17 | 85.9562 | 2.2153 | 1.835 / 42.7 | element 9 |
| 18 | -90.9969 | 0.0583 | air |  |
| 19 | 73.2393 | 1.9717 | 1.835 / 42.7 | element 10 |
| 20 | -261.32 | 2.5097 | air |  |
| 21 | -33.3229 | 0.9624 | 1.7552 / 27.51 | element 11 |
| 22 | -332.3292 | d22 | air |  |
| 23 | 43.0189 | 4.1327 | 1.81554 / 44.36 | element 12 |
| 24 | -72.9896 | 1.8213 | air |  |
| 25 | -7770.1032 | 2.4724 | 1.80518 / 25.43 | element 13, asphere |
| 26 | 31.5163 | 2.601 | air |  |
| 27 | 520.4069 | 2.6576 | 1.741 / 52.68 | element 14 |
| 28 | -60.4719 | d28 | air |  |
| 29 | 66.1954 | 4.2625 | 1.741 / 52.68 | element 15 |
| 30 | -761.1899 | 3.0164 | air |  |
| 31 | -46.5444 | 1.7591 | 1.84666 / 23.88 | element 16 |
| 32 | -62.7331 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.8346E-06 | -7.4005E-09 | 6.4497E-11 | -7.8353E-14 |
| 25 | 0 | -3.0209E-06 | -8.2884E-09 | 3.1131E-11 | -6.8975E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.752 | mm | 0.143 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 58.575 | mm | 0.234 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 101.449 | mm | 0.406 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
