# Small camera lens, 5 elements

- lens: US8477432B2/embodiment-2
- source: US8477432B2
- example: Embodiment 2 (Tables 3 and 4), in text.md
- type: camera lens, small sensor
- elements: 5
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

A camera lens with five aspheric plastic elements by Hon Hai.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.670118 | 0.9999943 | 1.531131 / 55.753858 | element 1, asphere |
| 2 | 2.5 | 3.188379 | air | asphere |
| 3 | infinity | 0.199998 | air | stop |
| 4 | 3.875391 | 1.684171 | 1.531131 / 55.753858 | element 2, asphere |
| 5 | -4.924176 | 1.391732 | air | asphere |
| 6 | -2.83694 | 0.9999902 | 1.63272 / 23.239886 | element 3, asphere |
| 7 | 18.71234 | 0.06335446 | air | asphere |
| 8 | -27.57643 | 1.997386 | 1.531131 / 55.753858 | element 4, asphere |
| 9 | -3.103087 | 0.1999878 | air | asphere |
| 10 | 3.973711 | 2.912344 | 1.531131 / 55.753858 | element 5, asphere |
| 11 | 4.760514 | 1.4860021 | air | asphere |
| 12 | infinity | 0.8 | 1.516800 / 64.167336 | filter |
| 13 | infinity | 0.0999999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.8690783E-03 | -2.3114941E-04 | 3.4552589E-06 |
| 2 | 0 | 5.0407279E-03 | -4.7765659E-04 | -6.736511E-07 |
| 4 | 0 | 2.0825072E-03 | 1.5065482E-04 | -6.3299017E-06 |
| 5 | 0 | 3.4320261E-03 | 5.0493547E-05 | -1.3243249E-05 |
| 6 | 0 | -7.9648702E-03 | -8.367926E-06 | 1.1134652E-04 |
| 7 | 0 | -1.1283673E-02 | 1.8089078E-03 | -7.0948947E-05 |
| 8 | 0 | 4.7641918E-03 | 1.1196558E-03 | -9.9506909E-05 |
| 9 | 0 | 4.8436948E-03 | 8.6883105E-04 | 5.3798597E-05 |
| 10 | 0 | -5.2676713E-03 | -8.7585082E-05 | -4.7304849E-06 |
| 11 | 0 | -6.1126345E-03 | -4.6790906E-04 | 2.5108534E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0.0999999 | mm | 0.02 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
