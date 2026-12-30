# Projection system with a curved mirror, 10 lenses, f/2

- lens: US10824059B2/example-2
- source: US10824059B2
- example: Example 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.84
- f_number: 2
- half_field_deg: 71.9
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 10 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 101 to 170 times. 7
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
- Stop: surface 13.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d15 | d17 | d19 | d20 |
|---|---|---|---|---|
| 1 | 18.194 | 4.252 | 113 | -376.756 |
| 2 | 17.835 | 4.249 | 113.363 | -305.433 |
| 3 | 18.556 | 4.26 | 112.631 | -503.842 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | 826.547 | 4.793 | 1.92286 / 20.9 |  |
| 4 | sphere | -32.098 | 0.15 | air |  |
| 5 | sphere | 18.689 | 6 | 1.757 / 47.8 |  |
| 6 | sphere | -753.54 | 1 | 1.92286 / 20.9 |  |
| 7 | sphere | 19.533 | 4 | 1.51633 / 64.1 |  |
| 8 | sphere | 92.555 | 1.669 | air |  |
| 9 | sphere | 12.438 | 5 | 1.48749 / 70.2 |  |
| 10 | sphere | -20.781 | 1 | 2.001 / 29.1 |  |
| 11 | sphere | 7.53 | 3.5 | 1.53172 / 48.8 |  |
| 12 | sphere | 90.116 | 0.626 | air |  |
| 13 | sphere | infinity | 4 | air | stop |
| 14 | even asphere | -18.968 | 2 | 1.92286 / 20.9 |  |
| 15 | even asphere | -12.388 | d15 | air |  |
| 16 | even asphere | 15.653 | 4.034 | 1.53116 / 56.0 |  |
| 17 | even asphere | 84.941 | d17 | air |  |
| 18 | even asphere | -5291.749 | 1.8 | 1.53116 / 56.0 |  |
| 19 | even asphere | 17.902 | d19 | air |  |
| 20 | even asphere | -32.63 | d20 | mirror |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 14 | 2.33407 | -4.4759E-05 | 0 | 0 | 0 | 0 | 0 |
| 15 | 1.23752 | -2.2674E-05 | 1.0675E-07 | 6.8553E-09 | 0 | 0 | 0 |
| 16 | 0 | -4.6664E-05 | 2.7283E-07 | -3.5462E-09 | 2.5965E-12 | 0 | 0 |
| 17 | 0 | 1.1546E-04 | 3.4973E-07 | -6.3042E-09 | 1.2651E-11 | 0 | 0 |
| 18 | -89 | 8.4106E-05 | -2.006E-07 | 6.7402E-10 | -3.3643E-12 | 0 | 0 |
| 19 | -0.14237 | -1.2854E-04 | 4.2684E-07 | -1.1337E-09 | -2.2743E-13 | 0 | 0 |
| 20 | -0.80452 | 3.5649E-06 | -2.641E-09 | 2.3227E-12 | -1.4153E-15 | 4.8696E-19 | -6.9656E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.84 | mm | 0.0114 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The table prints a half angle of view of 71.9 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so
  this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
