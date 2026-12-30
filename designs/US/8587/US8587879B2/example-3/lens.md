# Camera lens with inner focusing, 28.33 mm, f/2

- lens: US8587879B2/example-3
- source: US8587879B2
- example: Example 3, in text.md
- type: camera lens, prime
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 28.33 to 28.36
- f_number: 2
- half_field_deg: 16.76 to 15.55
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | infinity | 28.33 | 2 | 16.76 | 1.5 | 3.04 |
| 2 | 1143 | 28.4 | 2 | 16.32 | 1.97 | 2.57 |
| 3 | 404 | 28.36 | 2 | 15.55 | 2.84 | 1.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.746 | 2.44 | 1.91082 / 35.2 | element 1 |
| 2 | -84.74 | 0.15 | air |  |
| 3 | 11.199 | 4.358 | 1.91082 / 35.2 | element 2, asphere |
| 4 | 22.008 | 0.8 | 2.00069 / 25.5 | element 3 |
| 5 | 8.198 | 4 | air |  |
| 6 | infinity | 3.095 | air | stop |
| 7 | -8.357 | 1 | 1.84666 / 23.8 | element 4, asphere |
| 8 | -11.15 | 0.3 | air | asphere |
| 9 | 22.517 | 3.902 | 1.91082 / 35.2 | element 5 |
| 10 | -29.82 | d10 | air |  |
| 11 | -79.568 | 0.8 | 1.84666 / 23.8 | element 6 |
| 12 | 14 | d12 | air | asphere |
| 13 | 32.737 | 4.253 | 1.88300 / 40.8 | element 7 |
| 14 | -25.745 | 15.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.66301E-06 | -1.21276E-07 | 1.69648E-09 | -1.79277E-11 |
| 7 | 0 | 3.562023E-04 | 1.26121E-06 | 3.15187E-08 | -1.50996E-11 |
| 8 | 0 | 2.66056E-04 | 5.09367E-08 | 2.99061E-08 | -3.38903E-10 |
| 12 | 0 | 1.13628E-05 | -5.64832E-07 | 1.193354E-09 | 3.02064E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.33 | mm | 0.113 | printed | the table of Example 3 |
| f_2 | focal length | position 2 | 28.4 | mm | 0.114 | printed | the table of Example 3 |
| f_3 | focal length | position 3 | 28.36 | mm | 0.113 | printed | the table of Example 3 |
| bf_1 | paraxial image distance from the last surface | position 1 | 15.8 | mm | 0.0632 | printed | the table of Example 3 |
| bf_2 | paraxial image distance from the last surface | position 2 | 15.8 | mm | 0.0632 | printed | the table of Example 3 |
| bf_3 | paraxial image distance from the last surface | position 3 | 15.8 | mm | 0.1 | printed | the table of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
