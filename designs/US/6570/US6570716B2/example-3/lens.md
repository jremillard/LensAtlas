# Zoom lens, 8 elements, 29.042 to 106.286 mm, f/4.96 to 13.6

- lens: US6570716B2/example-3
- source: US6570716B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.042 to 106.286
- f_number: 4.96 to 13.6
- half_field_deg: 36.67 to 10.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera comprising
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 29.042 to 106.286 mm at
f/4.96 to 13.6, with a half field of 36.67 to 10.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29.042 | 4.96 | 36.675 | 13.47 | 6.451862 |
| 2 | 55.721 | 8.2 | 20.185 | 5.5 | 33.164682 |
| 3 | 106.286 | 13.6 | 10.185 | 1.37 | 83.809177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.192 | 1.5 | 1.804 / 46.57 | element 1 |
| 2 | 9.172 | 4.7 | 1.70154 / 41.24 | element 2 |
| 3 | -1322.001 | 0.2 | air |  |
| 4 | 14.205 | 1.5 | 1.69895 / 30.13 | element 3 |
| 5 | 9.632 | 3.74 | 1.48749 / 70.23 | element 4 |
| 6 | -630.252 | 1.57 | air |  |
| 7 | 24.336 | 3.3 | 1.58313 / 59.38 | element 5, asphere |
| 8 | -21.149 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -35.853 | 1.9 | 1.52542 / 55.8 | element 6, asphere |
| 11 | -39.426 | 0.3 | air |  |
| 12 | -52.711 | 2.2 | 1.64769 / 33.79 | element 7 |
| 13 | -25.938 | 4.6 | air |  |
| 14 | -10.58 | 1.5 | 1.741 / 52.64 | element 8 |
| 15 | -69.725 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.00484E-05 | 1.91018E-06 | -6.31226E-08 | 7.71051E-10 |
| 8 | 0 | 1.65332E-05 | 1.70742E-06 | -4.49943E-08 | 3.3159E-10 |
| 10 | -20.405 | -1.70899E-06 | 5.03253E-07 | -5.57267E-11 | 2.83563E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.042 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 55.721 | mm | 0.223 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.16 | mm | 0.133 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 106.286 | mm | 0.425 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 83.81 | mm | 0.335 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, K. The table gives 20.405, and this file uses -20.405 (another
  sign). Of all changes of one number it makes the picture sharpest: the blur on the axis is about 5
  times smaller, and over the field about 15 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
