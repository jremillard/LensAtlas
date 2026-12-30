# Projection system with a curved mirror, 9 lenses

- lens: US8164838B2/example-3
- source: US8164838B2
- example: Example 3, in text.md
- type: projection lens
- elements: 12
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
"Projection optical system and projection type image display device". 9 lenses make a real image of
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
| 3 | sphere | 122.6 | 6.2 | 1.6968 / 55.46 |  |
| 4 | sphere | -44.762 | 0.25 | 1.5138 / 52.97 |  |
| 5 | even asphere | -35.81 | 0.2 | air |  |
| 6 | sphere | 57.282 | 6.8 | 1.497 / 81.54 |  |
| 7 | sphere | -45.696 | 0.1 | air |  |
| 8 | sphere | 80 | 7 | 1.48749 / 70.44 |  |
| 9 | sphere | -22.188 | 1.6 | 1.84666 / 23.78 |  |
| 10 | sphere | 47.103 | 11.633 | air |  |
| 11 | sphere | -108.333 | 3 | 1.80518 / 25.46 |  |
| 12 | sphere | -26.224 | 12 | air |  |
| 13 | sphere | infinity | 32.572 | air | stop |
| 14 | sphere | 37.665 | 6.5 | 1.53172 / 48.84 |  |
| 15 | sphere | infinity | 9.569 | air |  |
| 16 | sphere | -22.984 | 2.5 | 1.80518 / 25.46 |  |
| 17 | sphere | -40.072 | 2.326 | air |  |
| 18 | even asphere | -40.424 | 3 | 1.53116 / 56.05 |  |
| 19 | even asphere | 117.195 | 80 | air |  |
| 20 | even asphere | -59.377 | -50 | mirror |  |
| 21 | sphere | -398.379 | 750 | mirror |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1.02339 | 7.42537E-06 | 2E-09 | 0 | 0 | 0 |
| 18 | -1 | 8.77205E-06 | -8.86098E-09 | 2.51742E-11 | -6.63065E-14 | 4.18499E-17 |
| 19 | -1 | -2.46976E-05 | 1.68498E-08 | -4.95361E-11 | 7.83836E-14 | -6.30139E-17 |
| 20 | -0.552675 | 6.80588E-08 | -8.2635E-11 | 4.98416E-14 | -2.65492E-17 | 4.31562E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| r1 | focal length of the whole system over that of the lenses alone (surfaces 1 to 19), without sign |  | 0.369 |  | 0.004 | printed | Table 6 |
| r2 | focal length of the first lens group (surfaces 1 to 12) over that of the second (surfaces 13 to 19), without sign |  | 0.39 |  | 0.005 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the lens with the surfaces 8 and 9 is printed as 1.47849, 1.48749
  is meant (Abbe number 70.44, the glass of the other examples). Only then is the picture sharp for
  the printed place of the display.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
