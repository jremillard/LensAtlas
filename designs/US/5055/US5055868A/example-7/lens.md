# Viewfinder, 7 elements, angular magnification 0.374 to 1.04

- lens: US5055868A/example-7
- source: US5055868A
- example: Numerical Example 7 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 27.7 to 7.15
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification finder of real image
type". It has 7 elements, 3 of the surfaces are aspheric. The angular magnification is 0.374 to
1.04. The table gives 2 positions.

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
| 1 | 0.37375 | 27.7 | 26.39 | 21.93 |
| 2 | 1.03735 | 7.15 | 14.32 | 56.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.63 | 6 | 1.49171 / 57.4 | element 1 |
| 2 | -6.5 | 13 | air | asphere |
| 3 | 10.58 | 4 | 1.49171 / 57.4 | element 2 |
| 4 | 99.6 | d4 | air |  |
| 5 | 7.27 | 5 | 1.49171 / 57.4 | element 3, asphere |
| 6 | -13.28 | 2.47 | air |  |
| 7 | -105.28 | 2 | 1.80518 / 25.4 | element 4 |
| 8 | 6.46 | 3.36 | air |  |
| 9 | 19.62 | 4 | 1.49171 / 57.4 | element 5 |
| 10 | -13.54 | d10 | air |  |
| 11 | 18.93 | 3 | 1.49171 / 57.4 | element 6 |
| 12 | infinity | 28.8 | air |  |
| 13 | 30 | 3.5 | 1.49171 / 57.4 | element 7, asphere |
| 14 | -32.15 | 16 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 6.759E-04 | -6.681E-06 | 4.457E-07 | 0 |
| 5 | 0 | -5.329E-04 | -2.221E-06 | 3.156E-08 | -3.267E-09 |
| 13 | 0 | -1.451E-04 | 1.163E-05 | -5.892E-07 | 1.013E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -389 | mm | 1.56 | printed | Numerical Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated -400.74). The
  light leaves a viewfinder nearly parallel, so the focal length of the whole changes strongly with
  the last digits.
- B to E are taken as the terms of 4th to 10th order of the asphere.
- No magnification is printed for this example; the value here is calculated.
- The eyepiece has the eye 16 or 17 mm behind it (last row).
- With the printed numbers the light leaves with -0.93, -0.48 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
