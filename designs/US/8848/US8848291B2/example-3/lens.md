# Camera lens with inner focusing, 30 mm, f/2

- lens: US8848291B2/example-3
- source: US8848291B2
- example: Example 3, in text.md
- type: camera lens, prime
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30 to 30.05
- f_number: 2 to 2.1
- half_field_deg: 15.7 to 14.6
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
| 1 | infinity | 30 | 2 | 15.7 | 1.5 | 3.614 |
| 2 | 1215 | 30.07 | 2 | 15.3 | 2.1225 | 2.9915 |
| 3 | 402 | 30.05 | 2.1 | 14.6 | 3.4139 | 1.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.7846 | 2.9122 | 1.91082 / 35.25 | element 1 |
| 2 | -54.7799 | 0.2 | air |  |
| 3 | 18.0573 | 1.7681 | 1.91082 / 35.25 | element 2 |
| 4 | 31.2689 | 1.6294 | air |  |
| 5 | -32.9967 | 0.8 | 1.70620 / 29.22 | element 3 |
| 6 | 12.0203 | 2.8263 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | -46.32 | 0.8 | 1.83949 / 23.98 | element 4, asphere |
| 9 | -153.1652 | 0.437 | air |  |
| 10 | 22.4845 | 3.8389 | 1.74564 / 51.53 | element 5 |
| 11 | -22.689 | d11 | air |  |
| 12 | -57.6585 | 0.8 | 1.58144 / 40.89 | element 6 |
| 13 | 15.4524 | d13 | air |  |
| 14 | 58.8737 | 3.215 | 1.72916 / 54.67 | element 7 |
| 15 | -22.7664 | 21.4268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1E-06 | 1E-08 | -7E-10 | 1E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | the table of Example 3 |
| f_2 | focal length | position 2 | 30.07 | mm | 0.12 | printed | the table of Example 3 |
| f_3 | focal length | position 3 | 30.05 | mm | 0.12 | printed | the table of Example 3 |
| bf_1 | paraxial image distance from the last surface | position 1 | 21.4268 | mm | 0.0857 | printed | the table of Example 3 |
| bf_2 | paraxial image distance from the last surface | position 2 | 21.4268 | mm | 0.0857 | printed | the table of Example 3 |
| bf_3 | paraxial image distance from the last surface | position 3 | 21.4268 | mm | 0.0857 | printed | the table of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of surface 8 are printed as round numbers (1.00000 x 10^-6).
- The table was read by an AI from the text of the patent and traced before it was taken.
