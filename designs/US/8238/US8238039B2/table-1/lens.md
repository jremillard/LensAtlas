# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.39 to 5.55

- lens: US8238039B2/table-1
- source: US8238039B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.39 to 5.55
- half_field_deg: 38.94 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
equipped with the variable power optical system, and method for manufacturing variable power optical
system". It has 18 elements and 3 aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.39 to
5.55, with a half field of 38.94 to 6.07 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.39 | 38.94 | 2.07 | 26.242 | 6.25 | 37.966307 |
| 2 | 70 | 4.66 | 11.145 | 38.567 | 8.138 | 2.232 | 62.989608 |
| 3 | 131 | 5.55 | 6.07 | 49.422 | 1.8 | 1.45 | 79.536466 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.7091 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 69.0393 | 7.6047 | 1.48749 / 70.23 | element 2 |
| 3 | -613.451 | 0.1 | air |  |
| 4 | 58.5782 | 6.034 | 1.658441 / 50.88 | element 3 |
| 5 | 211.3695 | d5 | air |  |
| 6 | 277.8767 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 133.7106 | 1.2 | 1.816 / 46.63 | element 5 |
| 8 | 14.4529 | 6.684 | air |  |
| 9 | -36.6145 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 55.0282 | 0.1 | air |  |
| 11 | 35 | 3.9063 | 1.84666 / 23.78 | element 7 |
| 12 | -37.5947 | 1.0681 | air |  |
| 13 | -22.3441 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -56.4883 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 38.9611 | 2.7439 | 1.516798 / 64.19 | element 9 |
| 17 | -45.5432 | 0.1 | air |  |
| 18 | 24.9617 | 3.4225 | 1.497 / 81.61 | element 10 |
| 19 | -36.3323 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | -313.2423 | 3 | air |  |
| 21 | -34.6816 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -35.1754 | 1 | 1.5168 / 64.1 | element 13 |
| 23 | 36.6948 | 1.5591 | 1.755199 / 27.51 | element 14 |
| 24 | 52.5702 | 1.5 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 55.855 | 3.901 | 1.51612 / 64.03 | element 15, asphere |
| 27 | -27.9232 | 0.5 | air |  |
| 28 | 500 | 3.3875 | 1.563839 / 60.67 | element 16 |
| 29 | -26.2504 | 1.3 | 1.834 / 37.16 | element 17 |
| 30 | 46.2587 | 0.8872 | air |  |
| 31 | 110 | 3.2902 | 1.658441 / 50.89 | element 18 |
| 32 | -38.6328 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.6735E-05 | -3.763E-08 | 8.6489E-11 | -4.9847E-14 |
| 21 | 4.9254 | 2.8656E-05 | 5.9168E-09 | 4.5711E-10 | 0 |
| 26 | -27.7202 | -1.2248E-05 | -2.8012E-08 | -1.9749E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.967 | mm | 0.152 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.99 | mm | 0.252 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.536 | mm | 0.318 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
