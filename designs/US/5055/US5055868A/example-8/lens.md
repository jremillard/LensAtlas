# Viewfinder, 8 elements, angular magnification 0.373 to 1.04

- lens: US5055868A/example-8
- source: US5055868A
- example: Numerical Example 8 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 27.7 to 7.15
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification finder of real image
type". It has 8 elements, 2 of the surfaces are aspheric. The angular magnification is 0.373 to
1.04. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d6 | d12 |
|---|---|---|---|---|
| 1 | 0.37332 | 27.7 | 24.2 | 24.06 |
| 2 | 1.03654 | 7.15 | 12.14 | 58.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 3.5 | 1.50137 / 56.4 | element 1 |
| 2 | -10.55 | 0.5 | air |  |
| 3 | 16.53 | 4 | 1.50137 / 56.4 | element 2 |
| 4 | -11.23 | 13 | air |  |
| 5 | 10.55 | 3.5 | 1.50137 / 56.4 | element 3 |
| 6 | 100 | d6 | air |  |
| 7 | 8.85 | 4.5 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -10.95 | 2.5 | air |  |
| 9 | -56.59 | 2 | 1.80518 / 25.4 | element 5 |
| 10 | 8.8 | 3.3 | air |  |
| 11 | 3279.75 | 3.5 | 1.49171 / 57.4 | element 6 |
| 12 | -9.99 | d12 | air |  |
| 13 | 18.34 | 3 | 1.49171 / 57.4 | element 7 |
| 14 | infinity | 28.8 | air |  |
| 15 | 30.07 | 3.5 | 1.49171 / 57.4 | element 8, asphere |
| 16 | -32.15 | 16 | air |  |
| 17 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -7.19E-04 | 2.723E-05 | -2.018E-06 | 5.503E-08 |
| 15 | 0 | -1.049E-04 | 4.284E-06 | -3.069E-08 | -2.786E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -388 | mm | 1.55 | printed | Numerical Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated -422.59). The
  light leaves a viewfinder nearly parallel, so the focal length of the whole changes strongly with
  the last digits.
- B to E are taken as the terms of 4th to 10th order of the asphere.
- The text prints E of surface 7 as "5.503D + 08"; it is 5.503D-08.
- No magnification is printed for this example; the value here is calculated.
- The eyepiece has the eye 16 or 17 mm behind it (last row).
- With the printed numbers the light leaves with -0.88, -0.25 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
