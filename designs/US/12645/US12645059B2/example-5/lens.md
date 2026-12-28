# Zoom lens, 12 elements, 16.472 to 34.344 mm, f/4.1 to 4.11

- lens: US12645059B2/example-5
- source: US12645059B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.472 to 34.344
- f_number: 4.1 to 4.11
- half_field_deg: 55.9 to 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 6 aspheric surfaces. The focal length is 16.472 to 34.344
mm at f/4.1 to 4.11, with a half field of 55.9 to 31.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.472 | 4.1 | 55.9 | 18.363 | 11.093 | 1.489 | 5.181 | 16.944 |
| 2 | 24.33 | 4.1 | 41.5 | 6.68 | 8.466 | 3.993 | 4.414 | 23.572 |
| 3 | 34.344 | 4.11 | 31.4 | 0.09 | 5.723 | 6.088 | 3.823 | 31.903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.12079 | 1.008 | 1.8061 / 40.93 | element 1 |
| 2 | 18.63589 | 2.544 | air |  |
| 3 | 22.41015 | 1.75 | 1.80625 / 40.91 | element 2, asphere |
| 4 | 12.71722 | 10.122 | air | asphere |
| 5 | -45.21763 | 0.609 | 1.48749 / 70.24 | element 3 |
| 6 | 46.49956 | 1.499 | air |  |
| 7 | 33.30794 | 3.292 | 1.78472 / 25.68 | element 4 |
| 8 | 616.35193 | d8 | air |  |
| 9 | 35.5109 | 1.865 | 1.90101 / 31.15 | element 5 |
| 10 | 153.05828 | 3.962 | air |  |
| 11 | 29.9439 | 0.8 | 1.9698 / 30.2 | element 6 |
| 12 | 12.48 | 4.246 | 1.58313 / 59.37 | element 7 |
| 13 | 3004.27257 | 1 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 15.77721 | 5.369 | 1.497 / 81.54 | element 8 |
| 16 | -43.53705 | 0.05 | air |  |
| 17 | 47.48712 | 2.368 | 1.9515 / 29.83 | element 9, asphere |
| 18 | 26.84414 | d18 | air | asphere |
| 19 | 112.64848 | 0.9 | 1.86037 / 42.88 | element 10 |
| 20 | 12.36541 | 6.991 | 1.54072 / 47.23 | element 11 |
| 21 | -22.8185 | d21 | air |  |
| 22 | -17.09252 | 1.25 | 1.7645 / 49.1 | element 12, asphere |
| 23 | -39.68078 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.16893355 | 1.086653E-05 | -6.1230899E-08 | 1.0277984E-10 | -4.4089606E-13 | 4.739136E-16 |
| 4 | -1.77392052 | 9.4178133E-05 | -1.3196465E-07 | 5.2365009E-10 | -3.1608411E-12 | 4.0881067E-15 |
| 17 | 0 | 4.222031E-05 | -6.8533108E-08 | 1.2488842E-09 | -1.3982652E-11 | 1.3273493E-14 |
| 18 | 0 | 8.1370459E-05 | 7.5435396E-08 | 5.3111752E-09 | -5.1422747E-11 | 3.9084096E-13 |
| 22 | 0 | -4.2185705E-05 | 4.6898715E-07 | -8.3984912E-09 | 6.0274094E-11 | -2.979765E-13 |
| 23 | -1 | -3.4295583E-05 | 2.9071859E-07 | -4.0302442E-09 | 1.875769E-11 | -5.4371494E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.472 | mm | 0.0659 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.942 | mm | 0.0678 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24.33 | mm | 0.0973 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.572 | mm | 0.0943 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 34.344 | mm | 0.137 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.903 | mm | 0.128 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
