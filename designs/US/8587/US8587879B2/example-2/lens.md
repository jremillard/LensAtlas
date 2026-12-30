# Camera lens with inner focusing, 40 mm, f/2

- lens: US8587879B2/example-2
- source: US8587879B2
- example: Example 2, in text.md
- type: camera lens, prime
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 40 to 38.72
- f_number: 2 to 2.16
- half_field_deg: 12.09 to 10.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Tamron. To focus, only one small lens group in the middle moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | infinity | 40 | 2 | 12.09 | 1.5 | 4.773 |
| 2 | 1617.695 | 39.84 | 2.04 | 11.77 | 2.225 | 4.048 |
| 3 | 400 | 38.72 | 2.16 | 10.85 | 4.572 | 1.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.22 | 4.219 | 1.88300 / 40.8 | element 1 |
| 2 | 218.633 | 0.2 | air |  |
| 3 | 17.836 | 2.517 | 1.72916 / 54.7 | element 2 |
| 4 | 35.075 | 1.608 | air |  |
| 5 | 682.87 | 0.8 | 1.80518 / 25.5 | element 3 |
| 6 | 12.539 | 3.317 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | 6515.162 | 0.8 | 1.68893 / 31.2 | element 4, asphere |
| 9 | 41.134 | 2.209 | air |  |
| 10 | 24.428 | 2.603 | 1.91082 / 35.2 | element 5 |
| 11 | -97.665 | d11 | air |  |
| 12 | -391.408 | 0.8 | 1.56732 / 42.8 | element 6 |
| 13 | 12.687 | d13 | air | asphere |
| 14 | 21.841 | 3.552 | 1.62041 / 60.3 | element 7 |
| 15 | -53.109 | 18.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.31522E-06 | 4.08403E-08 | 3.73283E-10 | 2.41864E-12 |
| 13 | 0 | -2.17308E-05 | -3.37294E-07 | 4.64174E-09 | -6.19872E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | the table of Example 2 |
| f_2 | focal length | position 2 | 39.84 | mm | 0.159 | printed | the table of Example 2 |
| f_3 | focal length | position 3 | 38.72 | mm | 0.155 | printed | the table of Example 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 18.85 | mm | 0.0754 | printed | the table of Example 2 |
| bf_2 | paraxial image distance from the last surface | position 2 | 18.85 | mm | 0.0754 | printed | the table of Example 2 |
| bf_3 | paraxial image distance from the last surface | position 3 | 18.85 | mm | 0.0754 | printed | the table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
