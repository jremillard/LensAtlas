# Zoom lens, 16 elements, 1 to 22.11 mm, f/1.66 to 3.12

- lens: US9285572B2/example-2
- source: US9285572B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 22.11
- f_number: 1.66 to 3.12
- half_field_deg: 36.9 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging device". It has 16
elements and 2 aspheric surfaces. The focal length is 1 to 22.11 mm at f/1.66 to 3.12, with a half
field of 36.9 to 1.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 36.9 | 0.21 | 9.84 | 2.49 | 0.47 |
| 2 | 6.26 | 2.52 | 6.4 | 7.3 | 2.75 | 0.92 | 2.04 |
| 3 | 22.11 | 3.12 | 1.8 | 9.65 | 0.4 | 1.9 | 1.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.9313 | 0.53 | 1.80518 / 25.42 | element 1 |
| 2 | 12.2355 | 2.21 | 1.49700 / 81.54 | element 2 |
| 3 | -307.8411 | 0.02 | air |  |
| 4 | 21.5205 | 0.99 | 1.49700 / 81.54 | element 3 |
| 5 | 160.8892 | 0.02 | air |  |
| 6 | 10.0527 | 1.23 | 1.80400 / 46.58 | element 4 |
| 7 | 29.7501 | d7 | air |  |
| 8 | 14.7192 | 0.19 | 1.88300 / 40.76 | element 5 |
| 9 | 1.8410 | 1.05 | air |  |
| 10 | -6.2824 | 0.17 | 1.88300 / 40.76 | element 6 |
| 11 | 8.7871 | 0.02 | air |  |
| 12 | 3.9476 | 1.06 | 1.80518 / 25.42 | element 7 |
| 13 | -3.6193 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 46.1323 | d14 | air |  |
| 15 | infinity | 1.18 | air | stop |
| 16 | 6.0050 | 0.19 | 1.83481 / 42.73 | element 9 |
| 17 | 3.0344 | 0.76 | 1.62588 / 35.70 | element 10 |
| 18 | 15.8013 | 0.7 | air |  |
| 19 | 9.8091 | 0.33 | 1.73077 / 40.51 | element 11 |
| 20 | 18.9491 | 0.02 | air |  |
| 21 | 8.6106 | 0.21 | 1.83481 / 42.73 | element 12 |
| 22 | 4.4395 | 0.63 | 1.49700 / 81.54 | element 13 |
| 23 | 37.1935 | d23 | air |  |
| 24 | 5.0131 | 0.66 | 1.54072 / 47.23 | element 14 |
| 25 | -185.6386 | 0.19 | 1.92286 / 18.90 | element 15 |
| 26 | 7.6413 | 0.19 | air |  |
| 27 | 6.2265 | 0.77 | 1.56867 / 58.50 | element 16, asphere |
| 28 | -5.2528 | d28 | air | asphere |
| 29 | infinity | 5.67 | 1.51632 / 64.00 | prism, filter or cover glass |
| 30 | infinity | 0 | 1.51632 / 64.00 | prism, filter or cover glass |
| 31 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 27 | -2.3469852 | -4.1842738E-06 | -7.1322915E-03 | 1.4219953E-02 | -1.0345866E-02 | -7.1946305E-03 | 1.0468983E-02 | 1.1055936E-03 | -5.3301334E-03 | 1.5592912E-03 | 1.8406481E-06 | 5.1587891E-04 | -4.4827065E-04 | 1.2059643E-04 | -1.0328974E-05 |
| 28 | -7.1337841 | -4.4672777E-05 | -7.5080429E-03 | 4.7852675E-03 | 4.9664059E-03 | -2.5233431E-02 | 3.2128565E-02 | -1.5903494E-02 | -4.2481828E-03 | 9.9538009E-03 | -3.9645171E-03 | -1.3832061E-03 | 1.8192242E-03 | -6.3449385E-04 | 7.9408898E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0057 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.61 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 6.26 | mm | 0.025 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.61 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 22.11 | mm | 0.0884 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.61 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The printed angle is the full field; half of it is given here.
