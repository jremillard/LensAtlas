# Zoom lens, 6 elements, 6.56 to 25.86 mm, f/2.86 to 6.9

- lens: US7502172B2/example-12
- source: US7502172B2
- example: Example 12, TABLE-US-00034 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.56 to 25.86
- f_number: 2.86 to 6.9
- half_field_deg: 30.01 to 7.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 6 elements and 7 aspheric surfaces. The focal length is 6.56 to 25.86 mm at
f/2.86 to 6.9, with a half field of 30.01 to 7.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.56 | 2.86 | 30.01 | 16.51 | 2.49 | 2.86 |
| 2 | 12.67 | 4.33 | 15.225 | 7.34 | 8.69 | 2.19 |
| 3 | 25.86 | 6.9 | 7.63 | 1.23 | 18.98 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.944 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 7401.919 | d2 | air | asphere |
| 3 | 6.282 | 1.22 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -857.948 | 0.1 | air | asphere |
| 5 | 6.206 | 1.15 | 1.51633 / 64.14 | element 3 |
| 6 | -5697.765 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 31.899 | 1.06 | 1.80518 / 25.42 | element 4 |
| 9 | 3.499 | d9 | air |  |
| 10 | -438.02 | 2.74 | 1.52542 / 55.78 | element 5 |
| 11 | -5.87 | d11 | air | asphere |
| 12 | -12.016 | 1 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -76.944 | 0.1 | air | asphere |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.361 | 2.91E-04 | -3.55384E-06 | -1.46834E-08 | 4.48856E-10 |
| 2 | -54123780.008 | 5.95382E-04 | -5.0498E-06 | -3.48145E-08 | 7.20173E-10 |
| 3 | -0.538 | 5.56671E-05 | -9.97132E-06 | 9.92E-07 | 0 |
| 4 | -1793111.847 | 2.95826E-04 | 1.93546E-06 | -7.03818E-08 | 0 |
| 11 | -3.691 | -8.73664E-04 | 1.38603E-05 | -2.07023E-07 | 2.82176E-09 |
| 12 | 3.531 | -3.47723E-03 | 1.13536E-04 | 1.61584E-06 | -2.0347E-08 |
| 13 | 193.221 | -3.8422E-03 | 3.42955E-05 | 6.55069E-06 | -7.12518E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.56 | mm | 0.0262 | printed | TABLE-US-00034 or the text next to it |
| f_2 | focal length | position 2 | 12.67 | mm | 0.0507 | printed | TABLE-US-00034 or the text next to it |
| f_3 | focal length | position 3 | 25.86 | mm | 0.103 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
