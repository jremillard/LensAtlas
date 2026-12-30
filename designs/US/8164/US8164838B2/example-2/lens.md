# Projection system with a curved mirror, 10 lenses

- lens: US8164838B2/example-2
- source: US8164838B2
- example: Example 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection optical system and projection type image display device". 10 lenses make a real image of
the display. A curved aspheric mirror behind them enlarges it on the screen. All surfaces share one
axis, and the display lies beside it. The table runs from the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 6 | air |  |
| 3 | even asphere | 34.646 | 7.742 | 1.48749 / 70.44 |  |
| 4 | sphere | -45.524 | 0.2 | air |  |
| 5 | sphere | 30.814 | 6 | 1.497 / 81.54 |  |
| 6 | sphere | -83.429 | 0.441 | air |  |
| 7 | sphere | 33.22 | 3.2 | 1.48749 / 70.44 |  |
| 8 | sphere | 4475.467 | 3.713 | air |  |
| 9 | sphere | -33.516 | 1.2 | 1.84666 / 23.78 |  |
| 10 | sphere | 21.32 | 10.852 | air |  |
| 11 | even asphere | 44.467 | 5 | 1.58144 / 40.89 |  |
| 12 | even asphere | -19.115 | 0.1 | air |  |
| 13 | sphere | infinity | 10 | air | stop |
| 14 | sphere | 87.432 | 1.4 | 1.62041 / 60.34 |  |
| 15 | sphere | 28.352 | 33.372 | air |  |
| 16 | sphere | 40.182 | 8 | 1.835 / 42.98 |  |
| 17 | sphere | 417.603 | 6.7 | air |  |
| 18 | sphere | -48.631 | 2.5 | 1.80518 / 25.46 |  |
| 19 | sphere | 2158.25 | 5.387 | air |  |
| 20 | even asphere | -59.481 | 3 | 1.53116 / 56.05 |  |
| 21 | even asphere | 46.782 | 16.894 | air |  |
| 22 | sphere | infinity | 4 | 1.5168 / 64.20 |  |
| 23 | sphere | -199.543 | 55 | air |  |
| 24 | even asphere | -62.218 | -55 | mirror |  |
| 25 | sphere | -199.543 | 750 | mirror |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.62611E-05 | 8.25232E-09 | -9.50332E-12 | 0 | 0 |
| 11 | 0 | -1.3422E-05 | -2.17122E-10 | 5.0602E-11 | 0 | 0 |
| 12 | -0.824172 | -3.94007E-06 | -2.197E-08 | 0 | 0 | 0 |
| 20 | -1 | 3.43174E-05 | -5.68307E-08 | 3.26772E-11 | -1.32439E-14 | -2.92802E-18 |
| 21 | -1 | -1.30698E-05 | 1.15533E-08 | -7.58439E-11 | 1.0543E-13 | -5.5059E-17 |
| 24 | -0.404298 | -1.89607E-08 | 7.46391E-11 | -7.145E-14 | 2.11869E-17 | -1.8283E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| r1 | focal length of the whole system over that of the lenses alone (surfaces 1 to 23), without sign |  | 0.367 |  | 0.004 | printed | Table 4 |
| r2 | focal length of the first lens group (surfaces 1 to 15) over that of the second (surfaces 16 to 23), without sign |  | 0.207 |  | 0.005 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the conic constants of the first mirror and of surface 12 are printed as
  -4.04298E-00 and -8.24172E+00, -4.04298E-01 and -8.24172E-01 are meant. Only with both is the
  picture sharp.
- The second mirror is the rear side of the last lens.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
