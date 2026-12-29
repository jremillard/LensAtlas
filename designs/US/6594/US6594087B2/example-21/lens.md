# Zoom lens, 16 elements, 7.146 to 50.05 mm, f/2 to 2.85

- lens: US6594087B2/example-21
- source: US6594087B2
- example: Example 21, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.146 to 50.05
- f_number: 2 to 2.85
- half_field_deg: 38.44 to 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements and 3
aspheric surfaces. The focal length is 7.146 to 50.05 mm at f/2 to 2.85, with a half field of 38.44
to 6.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.14571 | 2.0047 | 38.44 | 1.375 | 50.65754 | 21.3352 | 2.74731 | 7.02907 | 2.75 |
| 2 | 18.85522 | 2.3661 | 15.98 | 21.94583 | 14.25486 | 12.38223 | 5.18781 | 7.05019 | 9.0105 |
| 3 | 50.04974 | 2.8509 | 6.16 | 42.47373 | 5.45806 | 5.88901 | 10.57 | 6.86418 | 10.53508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.3405 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 59.5725 | 11 | 1.497 / 81.54 | element 2 |
| 3 | -1321.3547 | 0.275 | air |  |
| 4 | 47.596 | 6.1875 | 1.6968 / 55.53 | element 3 |
| 5 | 136.8909 | d5 | air |  |
| 6 | 140.668 | 1.901 | 1.8061 / 40.92 | element 4 |
| 7 | 13.7491 | 6.1875 | air | asphere |
| 8 | -60.0958 | 1.65 | 1.834 / 37.16 | element 5 |
| 9 | 61.9207 | 4.125 | air |  |
| 10 | -21.5206 | 1.375 | 1.6393 / 44.87 | element 6 |
| 11 | 56.5075 | 3.4375 | air |  |
| 12 | 96.6074 | 5.5 | 1.801 / 34.97 | element 7 |
| 13 | -25.9673 | d13 | air |  |
| 14 | infinity | 2.75 | air | stop |
| 15 | -40.0734 | 1.2375 | 1.60311 / 60.64 | element 8 |
| 16 | -78.4453 | d16 | air |  |
| 17 | 34.7554 | 4.8125 | 1.80809 / 22.76 | element 9 |
| 18 | 1028.4306 | 0.2062 | air |  |
| 19 | 60.9355 | 4.4 | 1.8061 / 40.92 | element 10, asphere |
| 20 | -29.1117 | 1.375 | 1.84666 / 23.78 | element 11 |
| 21 | 127.3373 | d21 | air |  |
| 22 | 32.2756 | 2.75 | 1.60342 / 38.03 | element 12 |
| 23 | 145.1897 | 1.375 | 1.7725 / 49.6 | element 13 |
| 24 | 16.7202 | d24 | air |  |
| 25 | 33.517 | 7.5625 | 1.497 / 81.54 | element 14 |
| 26 | -27.9038 | 0.2062 | air | asphere |
| 27 | 69.1174 | 1.375 | 1.84666 / 23.78 | element 15 |
| 28 | 19.6221 | 6.1875 | 1.497 / 81.54 | element 16 |
| 29 | -57.6668 | d29 | air |  |
| 30 | infinity | 23.375 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.375 | air |  |
| 32 | infinity | 2.2 | 1.54771 / 62.84 |  |
| 33 | infinity | 1.375 | air |  |
| 34 | infinity | 1.0313 | 1.523 / 55 |  |
| 35 | infinity | 3.2477 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -9.7269E-06 | -1.1309E-07 | 6.4969E-10 | 0 |
| 19 | 0 | -7.1713E-06 | -1.9289E-09 | -3.9414E-11 | 2.4197E-13 |
| 26 | 0 | -5.419E-07 | -2.7019E-08 | -3.8924E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.14571 | mm | 0.0286 | printed | lens table of Example 21 in text.md |
| f_2 | focal length | position 2 | 18.85522 | mm | 0.0754 | printed | lens table of Example 21 in text.md |
| f_3 | focal length | position 3 | 50.04974 | mm | 0.2 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
