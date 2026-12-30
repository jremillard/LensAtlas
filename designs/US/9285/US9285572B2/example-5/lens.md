# Zoom lens, 17 elements, 1 to 22.11 mm, f/1.67 to 3.12

- lens: US9285572B2/example-5
- source: US9285572B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 22.11
- f_number: 1.67 to 3.12
- half_field_deg: 36.9 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging device". It has 17
elements and 2 aspheric surfaces. The focal length is 1 to 22.11 mm at f/1.67 to 3.12, with a half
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

| position | focal length | F-number | half field (deg) | d7 | d14 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.67 | 36.9 | 0.21 | 9.73 | 2.37 | 0.47 |
| 2 | 6.24 | 2.52 | 6.4 | 7.19 | 2.75 | 0.84 | 2 |
| 3 | 22.11 | 3.12 | 1.8 | 9.47 | 0.47 | 1.88 | 0.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.8997 | 0.53 | 1.80518 / 25.42 | element 1 |
| 2 | 12.2542 | 2.26 | 1.49700 / 81.54 | element 2 |
| 3 | -161.0099 | 0.02 | air |  |
| 4 | 21.8370 | 1.01 | 1.49700 / 81.54 | element 3 |
| 5 | 213.9649 | 0.02 | air |  |
| 6 | 9.8751 | 1.25 | 1.80400 / 46.58 | element 4 |
| 7 | 29.3203 | d7 | air |  |
| 8 | 16.4363 | 0.19 | 1.88300 / 40.76 | element 5 |
| 9 | 1.8430 | 1.03 | air |  |
| 10 | -6.9124 | 0.17 | 1.88300 / 40.76 | element 6 |
| 11 | 7.9198 | 0.02 | air |  |
| 12 | 3.8093 | 0.91 | 1.84666 / 23.78 | element 7 |
| 13 | -5.2712 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 18.1887 | d14 | air |  |
| 15 | infinity | 1.18 | air | stop |
| 16 | 15.0718 | 0.55 | 1.74400 / 44.78 | element 9 |
| 17 | -8.9574 | 0.07 | air |  |
| 18 | -7.1761 | 0.19 | 1.83400 / 37.16 | element 10 |
| 19 | 4.3190 | 0.69 | 1.76182 / 26.52 | element 11 |
| 20 | -95.3957 | 0.7 | air |  |
| 21 | 7.7976 | 0.53 | 1.60311 / 60.64 | element 12 |
| 22 | -71.7491 | 0.02 | air |  |
| 23 | 6.9894 | 0.21 | 1.83481 / 42.73 | element 13 |
| 24 | 3.5499 | 0.64 | 1.49700 / 81.54 | element 14 |
| 25 | 11.1341 | d25 | air |  |
| 26 | 4.2762 | 0.62 | 1.51633 / 64.14 | element 15 |
| 27 | 15.3212 | 0.22 | 1.92286 / 18.90 | element 16 |
| 28 | 5.4361 | 0.21 | air |  |
| 29 | 5.4900 | 0.75 | 1.56867 / 58.50 | element 17, asphere |
| 30 | -6.0266 | d30 | air | asphere |
| 31 | infinity | 5.67 | 1.51632 / 64.00 | prism, filter or cover glass |
| 32 | infinity | 0 | 1.51632 / 64.00 | prism, filter or cover glass |
| 33 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 29 | -1.0018454883 | -7.9898975E-07 | -1.4525817E-03 | -4.9321637E-04 | 5.4605707E-04 | -1.3514024E-04 | -3.7802685E-05 | -2.3686218E-04 | 1.9468326E-04 | 2.8049223E-05 | -1.915607E-05 | -6.1061492E-05 | 5.1877463E-05 | -1.6139247E-05 | 1.8717212E-06 |
| 30 | -3.8141835 | 5.8556502E-08 | -7.2279272E-04 | -1.8563796E-04 | 1.1090776E-04 | -9.6438483E-06 | -7.1315497E-05 | 7.3475709E-05 | -4.9461437E-05 | 1.2304938E-05 | 1.2749181E-05 | -1.5739952E-05 | 7.999995E-06 | -2.0762595E-06 | 2.2460564E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00633 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.63 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 6.24 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.63 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 22.11 | mm | 0.0884 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.63 | mm | 0.0111 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The printed angle is the full field; half of it is given here.
