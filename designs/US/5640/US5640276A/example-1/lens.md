# Zoom lens, 12 elements, 39.1 to 130.3 mm, f/4.6 to 8

- lens: US5640276A/example-1
- source: US5640276A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 130.3
- f_number: 4.6 to 8
- half_field_deg: 28.92 to 9.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Four-unit zoom lens system having a high
zoom ratio". It has 12 elements and 2 aspheric surfaces. The focal length is 39.1 to 130.3 mm at
f/4.6 to 8, with a half field of 28.92 to 9.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.6 | 28.92 | 5 | 15.665 | 2 | 6.930676 |
| 2 | 71.4 | 6.1 | 16.83 | 19.912 | 6.905 | 8.909 | 19.274542 |
| 3 | 130.3 | 8 | 9.41 | 24.292 | 1.501 | 10.248 | 53.809953 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.242 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 29.951 | 0.5 | air |  |
| 3 | 25.6 | 4.5 | 1.497 / 81.61 | element 2 |
| 4 | 128.617 | d4 | air |  |
| 5 | -30.372 | 1 | 1.883 / 40.78 | element 3 |
| 6 | 28.077 | 0.98 | air |  |
| 7 | 61.121 | 1 | 1.7725 / 49.66 | element 4 |
| 8 | 15.648 | 0.92 | air |  |
| 9 | 20.157 | 3.5 | 1.78472 / 25.68 | element 5 |
| 10 | -57.101 | 1.5 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 28.234 | 4 | 1.53172 / 48.9 | element 6 |
| 13 | -36.707 | 1.2 | air | asphere |
| 14 | -165.778 | 1.5 | 1.80518 / 25.43 | element 7 |
| 15 | 16.94 | 5.5 | 1.56873 / 63.16 | element 8 |
| 16 | -15.393 | d16 | air |  |
| 17 | -54.273 | 4 | 1.7618 / 27.11 | element 9 |
| 18 | -23.97 | 2.17 | air |  |
| 19 | -19.193 | 2 | 1.804 / 46.57 | element 10, asphere |
| 20 | 322.297 | d20 | air |  |
| 21 | -354.23 | 3.5 | 1.76182 / 26.52 | element 11 |
| 22 | -34.534 | 1.21 | air |  |
| 23 | -25.047 | 2 | 1.804 / 46.57 | element 12 |
| 24 | 718.372 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 4.8167E-05 | 2.6683E-08 | 1.6257E-09 | -8.4437E-12 |
| 19 | 0.0012 | 1.4608E-05 | 2.8754E-08 | 3.2531E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 71.4 | mm | 0.286 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.3 | mm | 0.0772 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 130.3 | mm | 0.521 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.8 | mm | 0.215 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
