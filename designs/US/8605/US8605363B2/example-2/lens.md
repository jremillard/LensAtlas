# Camera lens with inner focusing, 29.1 mm, f/3.58

- lens: US8605363B2/example-2
- source: US8605363B2
- example: Example 2, in text.md
- type: camera lens, prime
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 29.1 to 19.4
- f_number: 3.58 to 4.13
- half_field_deg: 24.85 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony. To focus, only one small lens group in the middle moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | infinity | 29.1 | 3.58 | 24.85 | 1.8 | 13.01 |
| 2 | 21.784 | 19.4 | 4.13 | not given | 7.73 | 7.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.524 | 0.7 | 1.59201 / 67.02 | element 1, asphere |
| 2 | 7.844 | 5.77 | air | asphere |
| 3 | 1314.307 | 2.3 | 1.59270 / 35.45 | element 2 |
| 4 | -18.604 | 4.6 | air |  |
| 5 | infinity | 4.6 | air | stop |
| 6 | -100.502 | 0.7 | 1.75520 / 27.53 | element 3 |
| 7 | 23.311 | 4.18 | 1.48749 / 70.44 | element 4 |
| 8 | -23.571 | 0.5 | air |  |
| 9 | 29.769 | 3.93 | 1.55332 / 71.68 | element 5, asphere |
| 10 | -14.098 | d10 | air | asphere |
| 11 | -76.166 | 0.7 | 1.48749 / 70.44 | element 6 |
| 12 | 13.111 | 0.2 | 1.53610 / 41.21 | element 7 |
| 13 | 11.448 | d13 | air | asphere |
| 14 | 29.494 | 3.01 | 1.48749 / 70.44 | element 8 |
| 15 | 168.008 | 25.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.9726E-05 | 1.252E-06 | -4.2438E-08 | 4.3907E-10 |
| 2 | 0 | -1.4202E-04 | -6.7903E-07 | -7.3755E-08 | 5.1855E-12 |
| 9 | 0 | -2.9541E-05 | 1.6453E-07 | -3.3458E-09 | 5.5809E-11 |
| 10 | 0 | 6.1294E-05 | 1.5463E-07 | -3.0315E-09 | 5.5815E-11 |
| 13 | 0 | -4.7521E-05 | -5.7981E-07 | 4.4984E-09 | -7.0155E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | the table of Example 2 |
| f_2 | focal length | position 2 | 19.4 | mm | 0.0776 | printed | the table of Example 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 25.3 | mm | 0.101 | printed | the table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place.
- The table was read by an AI from the text of the patent and traced before it was taken.
