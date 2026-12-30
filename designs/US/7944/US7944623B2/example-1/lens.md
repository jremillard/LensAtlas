# Projection lens, 13 elements, 7.158 mm

- lens: US7944623B2/example-1
- source: US7944623B2
- example: first embodiment, tables 1 to 3, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very large field of view by Young Optics Inc. from the patent "Fixed-focus
lens". It has 13 elements. Light is traced from the screen to the light valve. The focal length is
7.158 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1506 | 5.481546 | 1.491756 / 57.44 | element 1, asphere |
| 2 | 19.36111 | 13.63087 | air | asphere |
| 3 | 38.78057 | 3.304252 | 1.693186 / 52.39 | element 2 |
| 4 | 18.77268 | 17.83565 | air |  |
| 5 | -65.7136 | 1.601909 | 1.810747 / 40.21 | element 3 |
| 6 | 25.06597 | 17.24127 | air |  |
| 7 | 56.48923 | 1.600779 | 1.846047 / 23.94 | element 4 |
| 8 | 25.50005 | 12.45584 | 1.687334 / 29.89 | element 5 |
| 9 | -84.9628 | 0.12708 | air |  |
| 10 | 27.43156 | 9.539539 | 1.54573 / 46.66 | element 6 |
| 11 | -220.912 | 1.427697 | air |  |
| 12 | 23.56202 | 1.6 | 1.804001 / 46.57 | element 7 |
| 13 | 14.47354 | 2.660639 | air |  |
| 14 | 22.18387 | 3.708987 | 1.64826 / 32.58 | element 8 |
| 15 | 43.90591 | 5.571267 | air |  |
| 16 | 34.04832 | 4.661462 | 1.512587 / 65 | element 9 |
| 17 | -15.7668 | 2.767975 | 1.804 / 46.57 | element 10 |
| 18 | 17.93661 | 7.2 | 1.497088 / 81.43 | element 11 |
| 19 | -23.7872 | 0.1 | air |  |
| 20 | infinity | 0.281594 | air | stop |
| 21 | 37.69937 | 1.6 | 1.832924 / 27.95 | element 12 |
| 22 | 16.28095 | 5.118393 | 1.497001 / 81.54 | element 13 |
| 23 | -19.2928 | 21.5 | air |  |
| 24 | infinity | 3 | 1.48749 / 70.24 | cover glass |
| 25 | infinity | 0.483 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.77 | 3.92E-06 | -6.11E-09 | 7.11E-12 | -4.44E-15 | 1.53E-18 | -2.16E-22 |
| 2 | -1.16 | 1E-05 | -9.76E-09 | -1.68E-12 | -2.83E-15 | 5.99E-18 | -2.03E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.483 | mm | 0.07 | printed | lens table of first embodiment, tables 1 to 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is focused by changing two spaces together: space 6 from 17.3 to 17.2 mm and space 15
  from 5.35 to 5.75 mm (table 3). The table holds one position.
- The focal length is not printed. It is calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
