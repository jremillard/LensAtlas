# Camera lens with inner focusing, 35.27 mm, f/2

- lens: US8587879B2/example-1
- source: US8587879B2
- example: Example 1, in text.md
- type: camera lens, prime
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 35.27 to 33.704
- f_number: 2 to 2.06
- half_field_deg: 13.56 to 12.85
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
| 1 | infinity | 35.27 | 2 | 13.56 | 1.5 | 3.795 |
| 2 | 1414.116 | 34.883 | 2.01 | 13.36 | 2.083 | 3.212 |
| 3 | 401.999 | 33.704 | 2.06 | 12.85 | 3.5945 | 1.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.088 | 2.941 | 1.91082 / 35.2 | element 1 |
| 2 | -78.854 | 0.2 | air |  |
| 3 | 16.767 | 2.831 | 1.91082 / 35.2 | element 2 |
| 4 | 60.401 | 0.879 | air |  |
| 5 | -153.141 | 0.8 | 1.84666 / 23.8 | element 3 |
| 6 | 13.386 | 3.013 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | -123.515 | 0.8 | 1.68893 / 31.2 | element 4, asphere |
| 9 | 66.188 | 5.54 | air |  |
| 10 | 48.146 | 2.497 | 1.91082 / 35.2 | element 5 |
| 11 | -30.362 | d11 | air |  |
| 12 | 69.746 | 0.8 | 1.68893 / 31.2 | element 6 |
| 13 | 12.168 | d13 | air | asphere |
| 14 | 18.127 | 2.638 | 1.72916 / 54.7 | element 7 |
| 15 | 145.59 | 17.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.29983E-07 | 8.66172E-08 | -1.0535E-09 | 1.64719E-11 |
| 13 | 0 | -1.93195E-05 | -2.22932E-07 | 1.22482E-09 | -3.13255E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.27 | mm | 0.141 | printed | the table of Example 1 |
| f_2 | focal length | position 2 | 34.883 | mm | 0.14 | printed | the table of Example 1 |
| f_3 | focal length | position 3 | 33.704 | mm | 0.135 | printed | the table of Example 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 17.5 | mm | 0.07 | printed | the table of Example 1 |
| bf_2 | paraxial image distance from the last surface | position 2 | 17.5 | mm | 0.07 | printed | the table of Example 1 |
| bf_3 | paraxial image distance from the last surface | position 3 | 17.5 | mm | 0.1 | printed | the table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
