# Zoom lens, 13 elements, 12.25 to 39.15 mm, f/2.88

- lens: US8988783B2/example-2
- source: US8988783B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.25 to 39.15
- f_number: 2.88
- half_field_deg: 44.76 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 13 elements and 6 aspheric surfaces. The focal length is 12.25 to 39.15 mm at
f/2.88, with a half field of 44.76 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.25 | 2.88 | 44.76 | 0.6563 | 17.6712 | 0.9257 | 3.9564 |
| 2 | 22.46 | 2.88 | 25.435 | 9.9959 | 5.2811 | 3.5932 | 10.6765 |
| 3 | 39.15 | 2.88 | 15.095 | 25.8169 | 2.0748 | 1.3369 | 24.4563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 402.829 | 2 | 1.92286 / 20.88 | element 1 |
| 2 | 130.2921 | 3.535 | 1.72916 / 54.68 | element 2 |
| 3 | 2906.2339 | 0.1 | air |  |
| 4 | 54.997 | 5.798 | 1.7725 / 49.6 | element 3 |
| 5 | 211.4953 | d5 | air |  |
| 6 | 171.3646 | 1.5 | 1.8061 / 40.88 | element 4, asphere |
| 7 | 12.4749 | 7.866 | air | asphere |
| 8 | -23.182 | 1 | 1.59282 / 68.63 | element 5 |
| 9 | 46.1881 | 0.1 | air |  |
| 10 | 31.2674 | 7.576 | 2.00069 / 25.46 | element 6 |
| 11 | -80.2075 | 2.691 | air |  |
| 12 | -17.1747 | 1 | 1.48749 / 70.23 | element 7 |
| 13 | -30.5038 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 17.1223 | 6.927 | 1.497 / 81.61 | element 8, asphere |
| 16 | -55.4253 | 4.917 | air | asphere |
| 17 | 18.4472 | 4.791 | 1.497 / 81.54 | element 9 |
| 18 | -25.8502 | 1 | 1.738 / 32.26 | element 10 |
| 19 | 16.2702 | 2.404 | air |  |
| 20 | 15.1109 | 3.626 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -52.0293 | d21 | air | asphere |
| 22 | 161.0226 | 1 | 1.48749 / 70.23 | element 12 |
| 23 | 17.1999 | d23 | air |  |
| 24 | infinity | 3.083 | 1.6398 / 34.46 | element 13 |
| 25 | -32.334 | 11.2026 | air |  |
| 26 | infinity | 4 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.3257E-06 | 2.9586E-08 | -1.3884E-10 | 2.31E-13 |
| 7 | -0.2106 | -4.2574E-06 | 3.9977E-08 | 6.3174E-10 | 0 |
| 15 | -0.2102 | -1.7046E-05 | -4.0879E-08 | 6.357E-11 | 0 |
| 16 | -0.8706 | -1.9028E-07 | -1.6238E-08 | -3.0427E-10 | 2.5628E-12 |
| 20 | -0.0238 | -2.9632E-05 | 6.7538E-08 | -1.0465E-10 | 0 |
| 21 | -7.4102 | 4.585E-05 | 1.1735E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.25 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.76 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 22.46 | mm | 0.0898 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.435 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 39.15 | mm | 0.157 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.095 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
