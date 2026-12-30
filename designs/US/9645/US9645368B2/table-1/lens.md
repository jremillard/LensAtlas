# Zoom lens, 11 elements, 5 to 24 mm, f/3.6 to 5.02

- lens: US9645368B2/table-1
- source: US9645368B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5 to 24
- f_number: 3.6 to 5.02
- half_field_deg: 40.2245 to 9.38343
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ABILITY ENTERPRISE CO., LTD. from the patent "Zoom lens". It has 11 elements and 8
aspheric surfaces. The focal length is 5 to 24 mm at f/3.6 to 5.02, with a half field of 40.2245 to
9.38343 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.6 | 40.2245 | 0.8 | 10.06 | 10.26 | 8.75 |
| 2 | 24 | 5.02 | 9.38343 | 10.18 | 0.68 | 3.366 | 15.651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.0803 | 0.75 | 1.9037 / 31.32 | element 1 |
| 2 | 12.1990 | 2 | air |  |
| 3 | infinity | 9.1 | 1.8467 / 23.78 | prism, filter or cover glass |
| 4 | infinity | 0.28 | air |  |
| 5 | -120.958 | 1.51 | 1.6516 / 58.55 | element 2 |
| 6 | -20.0431 | 0.1 | air |  |
| 7 | 14.385 | 2.55 | 1.5533 / 71.68 | element 3, asphere |
| 8 | -26.59 | d8 | air | asphere |
| 9 | -12.831 | 0.8 | 1.544 / 56.11 | element 4, asphere |
| 10 | 8.074 | 1.127 | air | asphere |
| 11 | -19.6712 | 1.68 | 1.8467 / 23.78 | element 5 |
| 12 | -5.006 | 0 | air |  |
| 13 | -5.006 | 0.65 | 1.8823 / 40.76 | element 6 |
| 14 | -132.871 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 11.953 | 1.07 | 1.4981 / 81.56 | element 7, asphere |
| 17 | -150 | d17 | air | asphere |
| 18 | 9.878 | 2 | 1.4970 / 81.61 | element 8 |
| 19 | -47.17 | 0.397 | air |  |
| 20 | 11.224 | 2 | 1.4970 / 81.61 | element 9 |
| 21 | -32.236 | 0 | air |  |
| 22 | -32.236 | 2 | 1.8061 / 33.27 | element 10 |
| 23 | 7.522 | 0.1 | air |  |
| 24 | 7.533 | 2 | 1.544 / 56.11 | element 11, asphere |
| 25 | 32.1223 | d25 | air | asphere |
| 26 | infinity | 0.3 | 1.5163 / 61.142 | prism, filter or cover glass |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.5 | 1.5163 / 61.142 | prism, filter or cover glass |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -4.1E-05 | 1.88E-07 | -1.5E-08 | 1.38E-10 | 0 |
| 8 | 0 | -2E-05 | 2.72E-07 | -1.2E-08 | 1.37E-10 | 0 |
| 9 | 0 | 1.078E-03 | -8.4E-05 | 5.37E-06 | -1.8E-07 | 2.23E-09 |
| 10 | 0 | 6.01E-04 | -3.9E-05 | -3.6E-06 | 7.21E-07 | -3.1E-08 |
| 16 | 0 | -5.5E-04 | 8.99E-07 | -7.1E-07 | -2E-07 | 0 |
| 17 | 0 | -4E-04 | -3.9E-06 | -2.8E-07 | -2E-07 | 0 |
| 24 | 0 | -1.9E-04 | 2.5E-05 | -2.3E-06 | 3.81E-08 | 0 |
| 25 | 0 | 5.22E-04 | 3.14E-05 | -1.9E-06 | 1.77E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.538 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8 | mm | 0.0393 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2245 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.785 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.38343 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table lists the stop S without a number between S14 and S15. It is surface 15 here, so the
  numbers from there on are one higher than in the patent.
- The patent puts aspheric terms on S17, S18, S25 and S26, but S25 and S26 are the plane faces of
  the filter. The text names the lenses L31 and L44 as aspheric; these have the faces S15, S16 and
  S23, S24. The numbers of the aspheric table are two too high there, and the terms are placed on
  L31 and L44 here. Only so do the rays of the field meet.
