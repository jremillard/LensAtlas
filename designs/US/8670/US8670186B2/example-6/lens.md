# Zoom lens, 13 elements, 4.85 to 103 mm, f/1.66 to 3.4

- lens: US8670186B2/example-6
- source: US8670186B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.85 to 103
- f_number: 1.66 to 3.4
- half_field_deg: 31.4 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 4.85 to 103 mm at f/1.66 to 3.4, with a
half field of 31.4 to 1.75 degrees. The table gives 2 positions.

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
| 1 | 4.85 | 1.66 | 31.4 | 0.65 | 24.85 | 9.08 | 9.16 |
| 2 | 103 | 3.4 | 1.75 | 24.01 | 1.49 | 15.22 | 3.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.9556 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 30.8076 | 5.51 | 1.497 / 81.5 | element 2 |
| 3 | 152.2689 | 0.1 | air |  |
| 4 | 37.1946 | 3.8 | 1.497 / 81.5 | element 3 |
| 5 | 226.7644 | 0.1 | air |  |
| 6 | 28.3054 | 3.5 | 1.72916 / 54.7 | element 4 |
| 7 | 65.6452 | d7 | air |  |
| 8 | 49.6015 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 5.7278 | 2.8 | air |  |
| 10 | -70.0909 | 0.61 | 1.90366 / 31.3 | element 6 |
| 11 | 7.9254 | 3.05 | 1.92286 / 18.9 | element 7 |
| 12 | infinity | 0.1 | air |  |
| 13 | 32.5958 | 1.1 | 1.53389 / 56 | element 8, asphere |
| 14 | 31.3837 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 8.5215 | 3 | 1.80348 / 40.5 | element 9, asphere |
| 17 | 33.5477 | 0.72 | air | asphere |
| 18 | 10.5 | 0.6 | 1.92286 / 18.9 | element 10 |
| 19 | 6.4 | d19 | air |  |
| 20 | 18.9108 | 2.4 | 1.48749 / 70.2 | element 11 |
| 21 | -18.9108 | 0.68 | air |  |
| 22 | -9.5251 | 0.55 | 1.92286 / 18.9 | element 12 |
| 23 | -13.6206 | 0.39 | air |  |
| 24 | infinity | 1.8 | 1.62299 / 58.2 | element 13 |
| 25 | -14.3151 | d25 | air |  |
| 26 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 27 | infinity | 2.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.2611764 | -5.6112744E-03 | 1.8472342E-02 | -8.3800974E-02 | 2.288406E-01 | -4.0828545E-01 | 5.0957715E-01 | -4.63994E-01 |
| 14 | 0.1797938 | -3.9770122E-03 | 4.6568032E-04 | 2.7269815E-05 | -7.3285772E-06 | -2.0248949E-06 | -3.5960454E-07 | -2.716684E-08 |
| 16 | -0.0914422 | 2.5007142E-04 | -4.5247178E-05 | -5.6881078E-07 | -4.3542743E-07 | 1.4000261E-08 | -3.0040236E-08 | -4.5388953E-09 |
| 17 | 0.0099415 | 3.6143324E-04 | 8.9948661E-05 | -5.6759826E-06 | -2.7739453E-06 | 3.9461639E-07 | -2.7307191E-08 | -1.1541869E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 3.1667363E-01 | -1.648069E-01 | 6.6048569E-02 | -2.0454941E-02 | 4.8821794E-03 | -8.8938937E-04 | 1.2134201E-04 |
| 14 | 2.4562338E-08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 6.5099726E-10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 1.6942914E-09 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | -1.1997289E-05 | 8.1144363E-07 | -3.3572686E-08 | 6.40642E-10 |
| 14 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 103 | mm | 0.412 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
