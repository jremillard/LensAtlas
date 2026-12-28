# Wide-angle lens, 16 elements, 24.25 mm, f/2.58

- lens: US12754396B2/example-1
- source: US12754396B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.25
- f_number: 2.58
- half_field_deg: 49.06
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 16 elements and 7 aspheric
surfaces. The focal length is 24.25 mm at f/2.58, with a half field of 49.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.063 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.9834 | 3.8369 | 1.717 / 47.9 | element 1 |
| 2 | 16.1337 | 5.2136 | air |  |
| 3 | 25.1324 | 1.5754 | 1.4971 / 81.6 | element 2, asphere |
| 4 | 15.6138 | 9.6047 | air | asphere |
| 5 | 7761.9528 | 3.5285 | 1.497 / 81.6 | element 3 |
| 6 | 25.9284 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 25.9284 | 9 | 1.85026 / 32.3 | element 5 |
| 8 | -539.9251 | 2.1106 | air |  |
| 9 | -38.0451 | 2.7531 | 1.92119 / 24 | element 6 |
| 10 | 63.7007 | 0.3146 | air |  |
| 11 | 31.3407 | 9 | 1.81055 / 41.1 | element 7, asphere |
| 12 | -104.9246 | 1.4983 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 45.0974 | 1.5 | 1.801 / 35 | element 8 |
| 15 | 25.767 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 25.767 | 6.8029 | 1.55032 / 75.5 | element 10 |
| 17 | -21.2814 | 2.2316 | air |  |
| 18 | 65.4234 | 3.6545 | 1.98612 / 16.5 | element 11 |
| 19 | -1297.0611 | 0.9152 | air |  |
| 20 | -192.0101 | 1.5933 | 1.68948 / 31 | element 12, asphere |
| 21 | 26.0668 | 8.9401 | air | asphere |
| 22 | 128.1058 | 7.5865 | 1.497 / 81.6 | element 13 |
| 23 | -26.6454 | 3.1613 | air |  |
| 24 | -42.9771 | 2.9819 | 1.77047 / 29.7 | element 14 |
| 25 | 40.8883 | 0.01 | 1.56732 / 42.8 | element 15 |
| 26 | 40.8883 | 7.9738 | 1.55332 / 71.7 | element 16 |
| 27 | -58.3434 | 15.8 | air | asphere |
| 28 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.79806E-05 | -4.42528E-07 | 1.66842E-09 | -3.20578E-12 | 0 |
| 4 | 0 | 4.55357E-05 | -5.70145E-07 | 1.02342E-09 | 4.49052E-13 | -2.1488E-14 |
| 11 | 0 | 1.88145E-05 | 5.12576E-08 | -5.68953E-11 | -2.03347E-12 | 7.15591E-15 |
| 12 | 0 | 4.53099E-05 | 1.00345E-07 | 7.86047E-10 | -5.743E-12 | 1.08705E-14 |
| 20 | 0 | -1.04448E-05 | 1.57072E-07 | -1.11369E-09 | 3.02164E-12 | 0 |
| 21 | 0 | -8.69629E-06 | 1.42837E-07 | -9.90342E-10 | 2.50361E-12 | 0 |
| 27 | 0 | 1.55188E-05 | -3.13592E-09 | 7.20771E-12 | -2.30043E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2499 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.063 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
