# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.47 to 5.77

- lens: US8238039B2/example-5
- source: US8238039B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.47 to 5.77
- half_field_deg: 39.03 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
equipped with the variable power optical system, and method for manufacturing variable power optical
system". It has 18 elements and 3 aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.47 to
5.77, with a half field of 39.03 to 6.09 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.47 | 39.035 | 2.07 | 29.519 | 5.843 | 37.996719 |
| 2 | 70 | 4.83 | 11.19 | 41.366 | 9.146 | 1.767 | 64.121713 |
| 3 | 131 | 5.77 | 6.095 | 53.61 | 2.394 | 1 | 80.958748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.8145 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 66.7419 | 7.5709 | 1.497 / 81.61 | element 2 |
| 3 | -1267.3183 | 0.1 | air |  |
| 4 | 60.4311 | 6.4106 | 1.603 / 65.47 | element 3 |
| 5 | 271.9391 | d5 | air |  |
| 6 | 280.298 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 116.0121 | 1.2 | 1.816 / 46.63 | element 5 |
| 8 | 14.8328 | 6.7543 | air |  |
| 9 | -31.238 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 55.8688 | 0.1 | air |  |
| 11 | 37.6211 | 3.7843 | 1.84666 / 23.78 | element 7 |
| 12 | -42.5664 | 1.8254 | air |  |
| 13 | -17.8616 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -25.2572 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 35.4547 | 2.5444 | 1.603 / 65.47 | element 9 |
| 17 | -49.0607 | 0.1 | air |  |
| 18 | 27.6369 | 3.0607 | 1.497 / 81.61 | element 10 |
| 19 | -35.3391 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | 849.7261 | 3 | air |  |
| 21 | -39.3954 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -39.5271 | 1 | 1.5168 / 64.12 | element 13 |
| 23 | 25 | 1.459 | 1.7552 / 27.51 | element 14 |
| 24 | 40.3853 | 1.5 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 57.1912 | 3.3608 | 1.48749 / 70.45 | element 15, asphere |
| 27 | -26.1998 | 0.5 | air |  |
| 28 | -31341.959 | 3.499 | 1.48749 / 70.45 | element 16 |
| 29 | -19.9 | 1.4 | 1.744 / 44.79 | element 17 |
| 30 | 48.2777 | 0.9461 | air |  |
| 31 | 141.0745 | 3.5724 | 1.48749 / 70.45 | element 18 |
| 32 | -25.6598 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.9888E-05 | -3.904E-08 | 8.4289E-11 | 1.3403E-13 |
| 21 | 5.5091 | 2.3043E-05 | -1.5129E-08 | 5.5978E-10 | -2.1966E-12 |
| 26 | -68.0889 | 1.0757E-05 | -3.209E-07 | 2.3271E-09 | -8.1168E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.997 | mm | 0.152 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.123 | mm | 0.256 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.959 | mm | 0.324 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
