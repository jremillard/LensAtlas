# Laser scanning lens for color prints, 3 elements, embodiment 3

- lens: US6075637A/embodiment-3
- source: US6075637A
- example: Embodiment 3 in text.md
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
| 1 | sphere | -78.39 | 7 | 1.78571 / 25.43 | element 1 |
| 2 | sphere | -392.64 | 4 | air |  |
| 3 | even asphere | 205.73 | 20 | 1.51882 / 56.38 | element 2, asphere |
| 4 | even asphere | -81.26 | 123.65 | air | asphere |
| 5 | XY polynomial | infinity | 7.35 | 1.51882 / 56.38 | element 3 |
| 6 | sphere | infinity | 185 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.09821E-06 | 4.09155E-10 | -1.23939E-13 | 2.06364E-17 |
| 4 | 0 | -2.08639E-07 | -5.32083E-11 | -7.83294E-16 | -1.40806E-18 |

| term | surface 5 |
|---|---|
| K | 0 |
| x^0 y^1 | -3.08698E-04 |
| x^0 y^2 | 5.73056E-06 |
| x^0 y^3 | -9.09531E-08 |
| x^0 y^4 | 1.78801E-08 |
| x^0 y^5 | -1.75829E-11 |
| x^0 y^6 | -6.4297E-13 |
| x^0 y^7 | 1.30993E-15 |
| x^2 y^0 | 0.00987934 |
| x^2 y^1 | -3.21539E-07 |
| x^2 y^2 | -2.18432E-07 |
| x^2 y^3 | -2.50097E-11 |
| x^2 y^4 | 5.06788E-12 |
| x^2 y^5 | 1.9799E-15 |
| x^2 y^6 | -3.30373E-17 |
| x^2 y^7 | -1.14756E-19 |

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
- Rays were traced in space at -25, -10, 0, 10 and 25 degrees. They land at -130.9, -52.4, 0.0,
  52.5, 131.5 mm. The focus along the scan line lies -1.5, -0.8, -0.1, 0.0, 0.8 mm behind the image
  plane, the one across it -1.5, 0.7, 1.4, 1.5, 1.0 mm.
- The table numbers the reflecting surface of the polygon mirror S0 and the image plane S7.
- The table was read by an AI from the text of the patent and traced before it was taken.
