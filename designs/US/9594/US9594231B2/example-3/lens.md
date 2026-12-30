# Wide-angle camera lens with inner focusing, 11 elements, 16.49 mm, f/2.88 to 2.91

- lens: US9594231B2/example-3
- source: US9594231B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.49
- f_number: 2.88 to 2.91
- half_field_deg: 53.5 to 53.14
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens with inner focusing by Tamron from the patent "Inner focusing lens". It has
11 elements with 8 aspheric surfaces. The focal length is 16.49 mm at f/2.88 to 2.91, with a half
field of 53.5 to 53.14 degrees. One lens inside moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 16.49 | 2.88 | 53.5 | infinity | 1.489 | 6.373 |
| 2 | not given | 2.91 | 53.14 | 158 | 2.539 | 5.323 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.863 | 2 | 1.5935 / 67.00 |  |
| 2 | 15.214 | 7.108 | air |  |
| 3 | 31.676 | 1.5 | 1.497 / 81.61 |  |
| 4 | 12.821 | 5.662 | air |  |
| 5 | 56.855 | 1.3 | 1.592 / 67.02 | asphere |
| 6 | 12.496 | 4.71 | air | asphere |
| 7 | 25.649 | 2.736 | 1.881 / 40.14 |  |
| 8 | -2872.181 | 10.427 | air |  |
| 9 | 29.34 | 1 | 1.881 / 40.14 |  |
| 10 | 11.062 | 5.282 | 1.4875 / 70.44 |  |
| 11 | -36.758 | 1.3 | air |  |
| 12 | infinity | 3.832 | air | stop |
| 13 | 32.994 | 4.343 | 1.4971 / 81.56 | asphere |
| 14 | -16.586 | d14 | air | asphere |
| 15 | 168.747 | 0.8 | 1.729 / 54.04 | asphere |
| 16 | 35.344 | d16 | air | asphere |
| 17 | -47.172 | 2.755 | 1.497 / 81.61 |  |
| 18 | -20.329 | 0.1 | air |  |
| 19 | -45.06 | 3.412 | 1.497 / 81.61 |  |
| 20 | -20.831 | 0.833 | air |  |
| 21 | -400 | 1.2 | 1.882 / 37.22 | asphere |
| 22 | 34.153 | 20.338 | air | asphere |
| 23 | infinity | 2.5 | 1.5168 / 64.20 | plane plate |
| 24 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.3716E-05 | 1.7317E-07 | -6.4139E-10 | 1.5464E-12 |
| 6 | 0 | -8.7141E-05 | -3.1834E-07 | 1.5577E-09 | -2.7154E-11 |
| 13 | 0 | -1.4834E-05 | -1.656E-07 | 1.3132E-09 | -1.6004E-11 |
| 14 | 0 | 2.5383E-05 | -2.6971E-07 | 1.9137E-09 | -1.9738E-11 |
| 15 | 0 | 4.8211E-05 | -8.0172E-07 | 1.0635E-08 | -4.7053E-11 |
| 16 | 0 | 5.9595E-05 | -8.2829E-07 | 1.1533E-08 | -4.9667E-11 |
| 21 | 0 | -7.972E-05 | -2.01E-07 | 2.0113E-09 | 7.706E-14 |
| 22 | 0 | -4.3301E-05 | -1.5941E-07 | 3.0911E-09 | -7.046E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.49 | mm | 0.066 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A8 of surface 16 as 1.1533e-9. Only with e-8, as in the sister examples, is the
  image sharp. 1.1533e-8 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
