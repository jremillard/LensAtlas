# Zoom lens, 18 elements, 18.5 to 105 mm, f/3.5 to 5.75

- lens: US8238039B2/table-21
- source: US8238039B2
- example: Table 21, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 105
- f_number: 3.5 to 5.75
- half_field_deg: 39.03 to 7.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
equipped with the variable power optical system, and method for manufacturing variable power optical
system". It has 18 elements and 3 aspheric surfaces. The focal length is 18.5 to 105 mm at f/3.5 to
5.75, with a half field of 39.03 to 7.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.5 | 39.035 | 2.11 | 27.055 | 6.97 | 38.035992 |
| 2 | 65 | 5.07 | 12.115 | 30.024 | 6.33 | 2.042 | 69.243707 |
| 3 | 105 | 5.75 | 7.595 | 40.623 | 1.8 | 1.45 | 81.98754 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.214 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 71.6646 | 6.4275 | 1.48749 / 70.23 | element 2 |
| 3 | -618.5043 | 0.1 | air |  |
| 4 | 53.9791 | 5.066 | 1.658441 / 50.88 | element 3 |
| 5 | 181.7249 | d5 | air |  |
| 6 | 128.7548 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 82.3773 | 1.2 | 1.804 / 46.57 | element 5 |
| 8 | 14.3017 | 7.0936 | air |  |
| 9 | -30.1601 | 1 | 1.804398 / 39.58 | element 6 |
| 10 | 50.9493 | 0.1 | air |  |
| 11 | 35 | 4.1886 | 1.84666 / 23.78 | element 7 |
| 12 | -33.099 | 1.234 | air |  |
| 13 | -19.806 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -41.079 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 44.3882 | 2.7436 | 1.516798 / 64.19 | element 9 |
| 17 | -35.2063 | 0.1 | air |  |
| 18 | 28.1737 | 3.3532 | 1.497 / 81.61 | element 10 |
| 19 | -29.103 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | -132.3158 | 3 | air |  |
| 21 | -34.888 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -35.1681 | 1 | 1.5168 / 64.1 | element 13 |
| 23 | 30.9424 | 1.6084 | 1.84666 / 23.78 | element 14 |
| 24 | 44.7542 | 1.5 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 225.3925 | 3.2 | 1.51612 / 64.03 | element 15, asphere |
| 27 | -32.3199 | 0.5 | air |  |
| 28 | 90 | 2.9457 | 1.563839 / 60.67 | element 16 |
| 29 | -51.4023 | 1.3 | 1.85026 / 32.35 | element 17 |
| 30 | 60.8086 | 1.3435 | air |  |
| 31 | -282.7585 | 3.6108 | 1.48749 / 70.41 | element 18 |
| 32 | -25 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.6187E-05 | -2.5887E-08 | 6.8033E-12 | 2.6969E-13 |
| 21 | 6.3084 | 2.9925E-05 | 6.0989E-08 | 4.0193E-10 | 0 |
| 26 | -187.0392 | -2.6128E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Table 21 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.036 | mm | 0.152 | printed | lens table of Table 21 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Table 21 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.245 | mm | 0.277 | printed | lens table of Table 21 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Table 21 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.987 | mm | 0.328 | printed | lens table of Table 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
