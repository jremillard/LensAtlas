# Camera lens with inner focusing, 38.53 mm, f/2

- lens: US8587879B2/example-4
- source: US8587879B2
- example: Example 4, in text.md
- type: camera lens, prime
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 38.53 to 37.31
- f_number: 2
- half_field_deg: 16 to 14.2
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
| 1 | infinity | 38.53 | 2 | 16 | 1.5 | 4.52 |
| 2 | 1557 | 38.36 | 2 | 15.5 | 2.2 | 3.83 |
| 3 | 401 | 37.31 | 2 | 14.2 | 4.32 | 1.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.947 | 4.087 | 1.88300 / 40.8 | element 1 |
| 2 | 2036.994 | 0.2 | air |  |
| 3 | 17.575 | 2.647 | 1.72916 / 54.7 | element 2 |
| 4 | 41.758 | 1.252 | air |  |
| 5 | -626.969 | 0.8 | 1.80518 / 25.5 | element 3 |
| 6 | 13.096 | 3.118 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | -185.378 | 0.8 | 1.68893 / 31.2 | element 4, asphere |
| 9 | 45.523 | 2.663 | air |  |
| 10 | 28.713 | 2.468 | 1.90366 / 31.3 | element 5 |
| 11 | -62.409 | d11 | air |  |
| 12 | -313.795 | 0.8 | 1.56732 / 42.8 | element 6 |
| 13 | 12.347 | d13 | air | asphere |
| 14 | 19.939 | 4.372 | 1.62041 / 60.3 | element 7 |
| 15 | -30.346 | 0.977 | air |  |
| 16 | -24 | 0.8 | 1.90270 / 31.0 | element 8 |
| 17 | -33.209 | 15.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.59362E-06 | 7.92123E-08 | -2.39664E-10 | 5.01713E-12 |
| 13 | 0 | -3.05079E-05 | -1.28827E-07 | -3.92826E-09 | 3.01816E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.53 | mm | 0.154 | printed | the table of Example 4 |
| f_2 | focal length | position 2 | 38.36 | mm | 0.153 | printed | the table of Example 4 |
| f_3 | focal length | position 3 | 37.31 | mm | 0.149 | printed | the table of Example 4 |
| bf_1 | paraxial image distance from the last surface | position 1 | 15.9 | mm | 0.0636 | printed | the table of Example 4 |
| bf_2 | paraxial image distance from the last surface | position 2 | 15.9 | mm | 0.0636 | printed | the table of Example 4 |
| bf_3 | paraxial image distance from the last surface | position 3 | 15.9 | mm | 0.097 | printed | the table of Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
