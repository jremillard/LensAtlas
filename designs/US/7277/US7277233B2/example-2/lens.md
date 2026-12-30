# Zoom lens, 6 elements, 8.16 to 23.519 mm, f/2.78 to 5

- lens: US7277233B2/example-2
- source: US7277233B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 23.519
- f_number: 2.78 to 5
- half_field_deg: 30.3 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system incorporating
it". It has 6 elements and 4 aspheric surfaces. The focal length is 8.16 to 23.519 mm at f/2.78 to
5, with a half field of 30.3 to 10.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.78 | 30.3 | 18.95 | 8.51 | 3.93 |
| 2 | 12.898 | 3.37 | 19.55 | 8.79 | 12.48 | 4.69 |
| 3 | 23.519 | 5 | 10.75 | 2.56 | 24.73 | 3.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 486.879 | 1.2 | 1.7433 / 49.33 | element 1 |
| 2 | 6.572 | 1.84 | air | asphere |
| 3 | 11.096 | 2.64 | 1.90366 / 31.31 | element 2 |
| 4 | 29.983 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 9.565 | 2.4 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -32.947 | 0.1 | air | asphere |
| 8 | 10.752 | 2.31 | 1.7725 / 49.6 | element 4 |
| 9 | -10.752 | 0.7 | 1.64769 / 33.79 | element 5 |
| 10 | 5.145 | d10 | air |  |
| 11 | 15.888 | 1.74 | 1.58313 / 59.46 | element 6 |
| 12 | -92.317 | d12 | air | asphere |
| 13 | infinity | 0.86 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.639 | -2.98759E-05 | 3.27427E-06 | -1.20087E-07 | 1.35884E-09 |
| 6 | 0 | -2.5003E-04 | -5.47642E-06 | -2.7567E-07 | 7.44525E-10 |
| 7 | 0 | 1.00025E-05 | -4.4699E-06 | -2.98489E-07 | 5.19077E-09 |
| 12 | 0 | 9.29735E-05 | -3.43799E-06 | 5.61229E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.898 | mm | 0.0516 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.519 | mm | 0.0941 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
