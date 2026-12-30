# Projection system with a curved mirror, 11 lenses, f/2

- lens: US10824059B2/example-1
- source: US10824059B2
- example: Example 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.83
- f_number: 2
- half_field_deg: 71.8
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 11 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 101 to 171 times. 7
surfaces are aspheric. All faces share one axis; only one half of the field is used. The table gives
3 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.06 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d17 | d19 | d21 | d22 |
|---|---|---|---|---|
| 1 | 5.808 | 7.587 | 60.119 | -376.756 |
| 2 | 5.652 | 7.614 | 60.247 | -305.59 |
| 3 | 5.946 | 7.552 | 60.016 | -503.072 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | 41.478 | 5.195 | 1.92286 / 20.9 |  |
| 4 | sphere | -44.377 | 0.15 | air |  |
| 5 | sphere | 38.163 | 6 | 1.497 / 81.5 |  |
| 6 | sphere | -18.859 | 1 | 1.92286 / 20.9 |  |
| 7 | sphere | 25.459 | 0.15 | air |  |
| 8 | even asphere | 12.5 | 6.166 | 1.497 / 81.5 |  |
| 9 | even asphere | -100.333 | 2.294 | air |  |
| 10 | sphere | 11.483 | 5.5 | 1.48749 / 70.2 |  |
| 11 | sphere | -11.328 | 1 | 2.001 / 29.1 |  |
| 12 | sphere | 8.663 | 4.5 | 1.92286 / 20.9 |  |
| 13 | sphere | -24.491 | 1.051 | air |  |
| 14 | sphere | infinity | 4 | air | stop |
| 15 | sphere | -24.932 | 1 | 2.001 / 29.1 |  |
| 16 | sphere | 13.443 | 3 | 1.84666 / 23.8 |  |
| 17 | sphere | -30.427 | d17 | air |  |
| 18 | even asphere | 14.32 | 3.5 | 1.53116 / 56.0 |  |
| 19 | even asphere | 34.843 | d19 | air |  |
| 20 | even asphere | -9.588 | 2 | 1.53116 / 56.0 |  |
| 21 | even asphere | -101.953 | d21 | air |  |
| 22 | even asphere | -29.99 | d22 | mirror |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 2.6279E-05 | 7.5019E-08 | 1.8515E-10 | 0 | 0 | 0 |
| 9 | 0 | 4.8641E-05 | -1.6686E-08 | -1.7012E-09 | 0 | 0 | 0 |
| 18 | 0 | -2.2504E-04 | 1.7238E-06 | -1.5666E-08 | 0 | 0 | 0 |
| 19 | 0 | -2.3357E-04 | 2.9542E-06 | -1.5173E-08 | 0 | 0 | 0 |
| 20 | -0.52745 | 1.5923E-04 | 1.5304E-06 | -4.5527E-09 | 0 | 0 | 0 |
| 21 | 0 | 4.8134E-05 | -4.5729E-07 | 1.9175E-09 | -5.453E-12 | 0 | 0 |
| 22 | -0.60293 | 3.0133E-06 | -1.7929E-09 | 1.6901E-12 | -7.3894E-16 | 3.3042E-20 | 6.1366E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.83 | mm | 0.0113 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The table prints a half angle of view of 71.8 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so
  this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
