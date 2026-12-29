# Zoom lens, 8 elements, 39.043 to 152.144 mm, f/4.74 to 12.86

- lens: US6519095B1/example-2
- source: US6519095B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.043 to 152.144
- f_number: 4.74 to 12.86
- half_field_deg: 28.05 to 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 39.043 to 152.144 mm at f/4.74 to 12.86, with a half field of
28.05 to 8 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39.043 | 4.735 | 28.05 | 1.99 | 10.344 | 7.576917 |
| 2 | 64.883 | 6.746 | 17.8 | 6.483 | 5.862 | 20.56956 |
| 3 | 152.144 | 12.859 | 8 | 11.526 | 0.799 | 62.386634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.177 | 3.35 | 1.51633 / 64.14 | element 1 |
| 2 | -101.393 | 1 | 1.74077 / 27.79 | element 2 |
| 3 | 69.734 | d3 | air |  |
| 4 | -75.376 | 1 | 1.801 / 34.97 | element 3 |
| 5 | 6.331 | 2 | 1.69895 / 30.13 | element 4 |
| 6 | 241.29 | 1 | air | asphere |
| 7 | infinity | 3 | air | stop |
| 8 | -290.082 | 1.78 | 1.48749 / 70.23 | element 5 |
| 9 | -9.025 | d9 | air | asphere |
| 10 | -22.366 | 0.981 | 1.6968 / 55.53 | element 6, asphere |
| 11 | 1541.997 | 0.913 | air |  |
| 12 | -76.68 | 2.72 | 1.84666 / 23.78 | element 7, asphere |
| 13 | -26.947 | 2.473 | air |  |
| 14 | -10.386 | 1.12 | 1.7725 / 49.6 | element 8, asphere |
| 15 | -39.172 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.1023E-04 | 1.562E-06 | 1.3219E-07 | 7.489E-10 |
| 9 | 0 | -1.1209E-05 | -4.0393E-06 | 1.6067E-07 | -3.8731E-09 |
| 10 | 0 | 3.3143E-05 | -4.029E-07 | 2.9193E-08 | -5.1135E-10 |
| 12 | 0 | 3.1433E-06 | 8.9492E-08 | -1.257E-08 | 1.0376E-11 |
| 14 | 0 | 4.2689E-05 | 9.4049E-07 | -1.3727E-08 | 3.132E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.043 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.58 | mm | 0.0303 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 64.883 | mm | 0.26 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.576 | mm | 0.0823 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 152.144 | mm | 0.609 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.398 | mm | 0.25 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
