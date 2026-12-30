# Viewfinder, 7 elements, angular magnification 0.37 to 1.04

- lens: US5055868A/example-4
- source: US5055868A
- example: Numerical Example 4 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.7 to 9.95
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification finder of real image
type". It has 7 elements, 3 of the surfaces are aspheric. The angular magnification is 0.37 to 1.04.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d10 |
|---|---|---|---|---|
| 1 | 0.37 | 27.7 | 37.23 | 12.09 |
| 2 | 0.67 | 15.7 | 24 | 20.24 |
| 3 | 1.04 | 9.95 | 16.86 | 32.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.2 | 6 | 1.49171 / 57.4 | element 1 |
| 2 | -6.82 | 13 | air | asphere |
| 3 | 12.32 | 4 | 1.49171 / 57.4 | element 2 |
| 4 | 99.6 | d4 | air |  |
| 5 | 7.21 | 5 | 1.49171 / 57.4 | element 3, asphere |
| 6 | -14.96 | 2.47 | air |  |
| 7 | -102.15 | 2 | 1.80518 / 25.4 | element 4 |
| 8 | 6.29 | 3.36 | air |  |
| 9 | 17.49 | 4 | 1.49171 / 57.4 | element 5 |
| 10 | -10.36 | d10 | air |  |
| 11 | 30 | 3 | 1.49171 / 57.4 | element 6 |
| 12 | infinity | 20 | air |  |
| 13 | 15 | 3.5 | 1.49171 / 57.4 | element 7, asphere |
| 14 | -26.39 | 16 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.945E-04 | -6.726E-07 | 2.489E-07 | 0 |
| 5 | 0 | -5.21E-04 | -1.197E-06 | -6.206E-08 | -3.372E-09 |
| 13 | 0 | -1.688E-04 | 1.031E-05 | -5.251E-07 | 9.732E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.37 |  | 0.0329 | printed | Numerical Example 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.67 |  | 0.0972 | printed | Numerical Example 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.04 |  | 0.106 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma_1` (calculated 0.34),
  `gamma_2` (calculated 0.582), `gamma_3` (calculated 0.944). They are 6 to 11 % lower than printed
  in both sister examples. The objective (focal length 12.00) and the eyepiece are sound, and the
  light leaves with about -1 dioptre as in the other examples, so the printed magnifications seem to
  be nominal ones.
- B to E are taken as the terms of 4th to 10th order of the asphere.
- The text prints D of surface 5 as "-6.2060 -08"; the letter D of the power of ten is lost
  (-6.2060D-08).
- The eyepiece has the eye 16 or 17 mm behind it (last row).
- With the printed numbers the light leaves with -1, -0.84, -0.51 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
