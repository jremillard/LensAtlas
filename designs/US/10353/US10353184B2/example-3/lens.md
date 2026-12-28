# Zoom lens, 11 elements, 9.192 to 25.233 mm, f/1.48 to 2.95

- lens: US10353184B2/example-3
- source: US10353184B2
- example: Practical Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.192 to 25.233
- f_number: 1.48 to 2.95
- half_field_deg: 40.76 to 17.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging apparatus and camera". It has 11 elements and 10 aspheric surfaces. The focal length
is 9.192 to 25.233 mm at f/1.48 to 2.95, with a half field of 40.76 to 17.43 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1916 | 1.48057 | 40.7617 | 0.4144 | 15.3725 | 10.3416 | 1.28 | 8.1242 | 0.7228 | 1.380553 |
| 2 | 15.2295 | 2.90325 | 27.4636 | 9.7595 | 8.7803 | 4.9164 | 1.06 | 8.7339 | 3.8656 | 1.411526 |
| 3 | 25.23333 | 2.94614 | 17.4263 | 22.0933 | 5.6566 | 1.04 | 1.06 | 11.8248 | 6.5806 | 1.380224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.5008 | 2.9522 | 1.72916 / 54.7 | element 1 |
| 2 | -186.0082 | d2 | air |  |
| 3 | -98.9964 | 1 | 1.805 / 40.9 | element 2, asphere |
| 4 | 18.5143 | d4 | air | asphere |
| 5 | -10.7138 | 0.3 | 1.5168 / 64.2 | element 3 |
| 6 | 244.221 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 244.221 | 1.0495 | 2.00272 / 19.3 | element 5 |
| 8 | -37.0517 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 14.7465 | 5.5144 | 1.55332 / 71.5 | element 6, asphere |
| 11 | -22.8404 | 1.2632 | air | asphere |
| 12 | 12.5126 | 3.8202 | 1.437 / 95.1 | element 7 |
| 13 | -75.8391 | 0.5273 | air |  |
| 14 | 382.097 | 0.3475 | 1.84666 / 23.8 | element 8 |
| 15 | 10.6115 | 1.47 | air |  |
| 16 | 15.4342 | 2.1853 | 1.58575 / 59.5 | element 9, asphere |
| 17 | 84.0121 | d17 | air | asphere |
| 18 | 16.2967 | 2.7513 | 1.6355 / 23.9 | element 10, asphere |
| 19 | 275.1718 | d19 | air | asphere |
| 20 | 11.3547 | 0.58 | 1.6355 / 23.9 | element 11, asphere |
| 21 | 6.8919 | 2.1783 | air | asphere |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 9.2363E-05 | -8.2443E-07 | 3.5475E-09 | -5.98128E-12 | 0 |
| 4 | -1.30883 | 1.16597E-04 | -4.7886E-07 | -3.78603E-09 | 2.47111E-11 | 0 |
| 10 | 0 | -4.52497E-05 | 1.53233E-07 | -2.92564E-09 | 6.93609E-12 | 0 |
| 11 | 0 | 8.03587E-05 | -7.14482E-08 | -1.65512E-09 | 7.3678E-12 | 0 |
| 16 | 0 | 6.68837E-05 | -1.03225E-07 | 1.25868E-08 | 0 | 0 |
| 17 | 0 | 5.17744E-05 | 5.15309E-07 | 2.64642E-08 | 0 | 0 |
| 18 | -0.36964 | -6.91874E-05 | -1.22432E-06 | -1.06864E-08 | 3.93438E-11 | 4.03249E-19 |
| 19 | -48 | -6.15781E-05 | -2.15667E-06 | 5.93216E-09 | -3.99169E-11 | -1.48595E-20 |
| 20 | -19 | -1.65466E-03 | 4.72767E-05 | -6.48132E-07 | 3.05812E-09 | -9.44119E-23 |
| 21 | -5.4878 | -1.52945E-03 | 4.99629E-05 | -7.24929E-07 | 3.41515E-09 | 5.19749E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1916 | mm | 0.0368 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.38054 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7617 deg, position 1 | 6.622 | mm | 0.132 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15.2295 | mm | 0.0609 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.4115 | mm | 0.00761 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.4636 deg, position 2 | 7.374 | mm | 0.147 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 25.23333 | mm | 0.101 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.38017 | mm | 0.0126 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.4263 deg, position 3 | 7.715 | mm | 0.154 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
