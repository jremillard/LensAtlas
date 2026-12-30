# Laser scanning lens for color prints, 3 elements, embodiment 4

- lens: US6075637A/embodiment-4
- source: US6075637A
- example: Embodiment 4 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens by Minolta that writes color pictures on film with a red, a green and a blue laser
beam. Lenses of glass with high and low dispersion keep the three colors together along the scan
line. The last lens is long and thin; its front or rear face has no axis of symmetry and works
mostly across the scan line. From the patent "Laser beam scanning optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the scan line, x across it. The patent calls the direction across z.
- XY polynomial: z = sum of the coefficients times x^m y^n. The curvature is only in the terms.
- The Abbe number is at the d line.

## System

- Object at a distance of -567 from surface 1. That is along the scan line (y): the light converges
  to that point. Across it (x) the object is a line on the turning mirror, 33 in front of surface 1.
- Stop: 33 in front of surface 1. It is the turning mirror.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text. Use a half scan angle of 25 degrees for drawings.
- Image plane: at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -76.9 | 7 | 1.78571 / 25.43 | element 1 |
| 2 | sphere | -346.56 | 4 | air |  |
| 3 | even asphere | 202.63 | 20 | 1.51882 / 56.38 | element 2, asphere |
| 4 | even asphere | -82.73 | 123.61 | air | asphere |
| 5 | XY polynomial | infinity | 7.39 | 1.51882 / 56.38 | element 3 |
| 6 | sphere | infinity | 185 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.07683E-06 | 3.00295E-10 | -3.35001E-14 | -7.08758E-19 |
| 4 | 0 | -1.89715E-07 | -6.55648E-11 | -1.9723E-14 | 1.15434E-17 |

| term | surface 5 |
|---|---|
| K | 0 |
| x^0 y^1 | 4.19175E-04 |
| x^0 y^2 | 1.84277E-05 |
| x^0 y^3 | -8.45122E-08 |
| x^0 y^4 | 1.66378E-08 |
| x^0 y^5 | -2.05367E-11 |
| x^0 y^6 | -6.23211E-13 |
| x^0 y^7 | 1.49468E-15 |
| x^2 y^0 | 0.00988779 |
| x^2 y^1 | -3.40238E-07 |
| x^2 y^2 | -2.20048E-07 |
| x^2 y^3 | -2.21497E-11 |
| x^2 y^4 | 5.1927E-12 |
| x^2 y^5 | 1.94814E-15 |
| x^2 y^6 | -3.41775E-17 |
| x^2 y^7 | -1.24812E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beta | magnification along the scan line | paraxial, near the axis | 0.5 |  | 0.006 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light arrives converging along the scan line: without the lenses it would come to a point 600
  mm behind the turning mirror. Across the scan line it comes to a line on the mirror.
- The surface with XY terms is not symmetric in y, because the light reaches the polygon mirror from
  the side.
- Rays were traced in space at -25, -10, 0, 10 and 25 degrees. They land at -131.0, -52.5, -0.0,
  52.4, 131.5 mm. The focus along the scan line lies -1.7, -0.9, -0.1, -0.1, 0.9 mm behind the image
  plane, the one across it -1.6, 0.7, 1.3, 1.4, 0.9 mm.
- The table numbers the reflecting surface of the polygon mirror S0 and the image plane S7.
- The table was read by an AI from the text of the patent and traced before it was taken.
