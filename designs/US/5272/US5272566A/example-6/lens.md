# Zoom lens, 8 elements, 36 to 102 mm, f/2.8 to 5.5

- lens: US5272566A/example-6
- source: US5272566A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.8 to 5.5
- half_field_deg: 30.14 to 11.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.8 to 5.5, with a half field of
30.14 to 11.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.8 | 30.14 | 4.058 | 2.403 | 14.751 | 6.999945 |
| 2 | 60.5 | 4 | 19.38 | 16.507 | 2.499 | 7.246 | 23.390788 |
| 3 | 102 | 5.5 | 11.83 | 21.599 | 1.577 | 2 | 51.930737 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.8425 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 18.5265 | 0.15 | air |  |
| 3 | 17.9785 | 3.2 | 1.6968 / 56.49 | element 2 |
| 4 | 37.519 | d4 | air |  |
| 5 | -22.6604 | 1.4709 | 1.8044 / 39.58 | element 3 |
| 6 | 20.0538 | 2.2 | 1.84666 / 23.78 | element 4 |
| 7 | -497.457 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 15.7649 | 2.3318 | 1.80518 / 25.43 | element 5 |
| 10 | 9.3315 | 6.0106 | 1.617 / 62.79 | element 6 |
| 11 | -23.6475 | d11 | air | asphere |
| 12 | -21.3076 | 3 | 1.84666 / 23.78 | element 7, asphere |
| 13 | -15.8954 | 2 | air |  |
| 14 | -12.7239 | 1.4 | 1.6968 / 56.49 | element 8 |
| 15 | -643.9197 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 5.7418E-05 | -6.7859E-08 | -1.0151E-10 | 2.9139E-11 |
| 12 | 0 | 2.3518E-05 | 4.9365E-08 | -2.9602E-10 | 6.5842E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.392 | mm | 0.0936 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.928 | mm | 0.208 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
