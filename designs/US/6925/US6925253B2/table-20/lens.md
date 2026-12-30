# Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.95, table 20

- lens: US6925253B2/table-20
- source: US6925253B2
- example: Table 20 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.9
- f_number: 2.75 to 4.95
- half_field_deg: 31.95 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 10 elements and 3 aspheric surfaces. The focal length is 5.3 to 15.9
mm at f/2.75 to 4.95, with a half field of 31.95 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.75 | 31.95 | 18.44 | 4.384 | 1.007 | 2.512435 |
| 2 | 9.18 | 3.55 | 19.36 | 7.518 | 9.565 | 1.007 | 2.512871 |
| 3 | 15.9 | 4.95 | 11.4 | 1.213 | 18.539 | 1.007 | 2.513536 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.699 | 1.27 | 1.7725 / 49.6 | element 1 |
| 2 | 6.11 | 2.591 | air |  |
| 3 | 29.594 | 1.15 | 1.60602 / 57.8 | element 2 |
| 4 | 9.474 | 2.875 | air | asphere |
| 5 | 14.979 | 2.146 | 1.74077 / 27.8 | element 3 |
| 6 | 56.178 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 9.513 | 2.24 | 1.66549 / 55.4 | element 4, asphere |
| 9 | -1034.853 | 1.634 | air |  |
| 10 | 8.973 | 2.2 | 1.6968 / 55.5 | element 5 |
| 11 | 84.439 | 0.98 | 1.80518 / 25.5 | element 6 |
| 12 | 5.875 | 0.77 | air |  |
| 13 | 18.554 | 2 | 1.60602 / 57.8 | element 7 |
| 14 | 1430.966 | d14 | air | asphere |
| 15 | 33.298 | 0.6 | 1.69895 / 30.1 | element 8 |
| 16 | 18.15 | 1.9 | 1.6968 / 55.5 | element 9 |
| 17 | -33.298 | d17 | air |  |
| 18 | infinity | 2.22 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.379249 | -3.22644E-04 | -7.65536E-06 | 2.11381E-07 | -8.71533E-09 |
| 8 | -0.168387 | -7.43394E-05 | 1.92885E-06 | -3.03006E-07 | 1.11126E-08 |
| 14 | 0 | 3.23678E-04 | -1.82572E-07 | 1.89247E-06 | -1.27875E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Table 20 in text.md |
| f_2 | focal length | position 2 | 9.18 | mm | 0.0367 | printed | Table 20 in text.md |
| f_3 | focal length | position 3 | 15.9 | mm | 0.0636 | printed | Table 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
