# Zoom lens, 17 elements, 19.051 to 269.075 mm, f/3.59 to 6.83

- lens: US11150450B2/example-4
- source: US11150450B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.051 to 269.075
- f_number: 3.59 to 6.83
- half_field_deg: 36.7 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 17 elements and 3 aspheric surfaces. The focal length is 19.051 to 269.075 mm at
f/3.59 to 6.83, with a half field of 36.7 to 3.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.051 | 3.587 | 36.699 | 2.242 | 31.761 | 1.576 | 6.382 | 1.949 | 31.774988 |
| 2 | 72.465 | 5.2 | 11.087 | 35.137 | 9.082 | 5.179 | 2.779 | 7.098 | 53.765924 |
| 3 | 269.075 | 6.834 | 3.021 | 69.619 | 1.313 | 5.345 | 2.613 | 1.975 | 90.504224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.346 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 81.008 | 9.449 | 1.48749 / 70.44 | element 2 |
| 3 | -610.798 | 0.131 | air |  |
| 4 | 68.193 | 6.7 | 1.497 / 81.61 | element 3 |
| 5 | 226.416 | d5 | air |  |
| 6 | 73.532 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 16.028 | 8.362 | air |  |
| 8 | -35.028 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 80.052 | 0.131 | air |  |
| 10 | 34.347 | 5.362 | 1.84666 / 23.78 | element 6 |
| 11 | -43.239 | 2.06 | air |  |
| 12 | -24.916 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | -642.555 | d13 | air |  |
| 14 | 24.444 | 3.479 | 1.58313 / 59.46 | element 8, asphere |
| 15 | -781.367 | 2.25 | air | asphere |
| 16 | infinity | 2.473 | air | stop |
| 17 | 134.453 | 1.182 | 1.84666 / 23.78 | element 9 |
| 18 | 29.936 | 5.51 | 1.497 / 81.61 | element 10 |
| 19 | -25.541 | d19 | air |  |
| 20 | -161.76 | 1.182 | 1.7725 / 49.62 | element 11 |
| 21 | 15.099 | 3.562 | 1.68893 / 31.16 | element 12 |
| 22 | 54.11 | d22 | air | asphere |
| 23 | -3364.237 | 2.985 | 1.58913 / 61.25 | element 13 |
| 24 | -29.448 | 1.266 | air |  |
| 25 | 22.776 | 5.258 | 1.54814 / 45.82 | element 14 |
| 26 | -30.258 | 1.313 | 1.92119 / 23.96 | element 15 |
| 27 | -731.583 | d27 | air |  |
| 28 | 737.883 | 1.887 | 1.84666 / 23.78 | element 16 |
| 29 | -61.147 | 1.182 | 1.7725 / 49.62 | element 17 |
| 30 | 34.326 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 2.3605E-06 | 2.1209E-07 | -2.0777E-09 | 2.3951E-11 | -4.6069E-14 |
| 15 | 0 | 3.2494E-05 | 1.9433E-07 | -1.0779E-09 | 1.4428E-11 | 0 |
| 22 | 0 | -7.3333E-06 | 9.7558E-09 | -6.0062E-10 | 3.8986E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.051 | mm | 0.0762 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.781 | mm | 0.127 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 72.465 | mm | 0.29 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 269.075 | mm | 1.08 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
