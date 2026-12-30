# Projection system with a curved mirror, 12 lenses, f/1.6

- lens: US9798125B2/example-4
- source: US9798125B2
- example: Example 4, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.711
- f_number: 1.6
- half_field_deg: 72.8
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system and projector". 12 lenses make a real image of the display. A concave aspheric mirror
behind them enlarges it on the screen, 100 to 169 times. 7 surfaces are aspheric. The lenses in the
middle move for focusing. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.5 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.313.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness behind the mirror.

| position | d19 | d23 | d26 |
|---|---|---|---|
| 1 | 5.733 | 13.81 | -501 |
| 2 | 4 | 15.543 | -409.575 |
| 3 | 7.543 | 12 | -663.853 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.91 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 28.524 | 9.6 | 1.49700 / 81.54 |  |
| 4 | sphere | -72.313 | 0.2 | air |  |
| 5 | sphere | 32.478 | 7 | 1.49700 / 81.54 |  |
| 6 | sphere | -87.794 | 1.2 | 1.84666 / 23.78 |  |
| 7 | sphere | 147.781 | 0.2 | air |  |
| 8 | sphere | 22.334 | 10.5 | 1.48749 / 70.24 |  |
| 9 | sphere | -18.208 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 47.623 | 0.7 | air |  |
| 11 | even asphere | 25.698 | 3 | 1.51633 / 64.06 |  |
| 12 | even asphere | 35.825 | 6 | air |  |
| 13 | sphere | infinity | 0 | air | stop |
| 14 | sphere | 28.025 | 4.2 | 1.84666 / 23.78 |  |
| 15 | sphere | -63.313 | 3.4 | air |  |
| 16 | even asphere | infinity | 1.8 | 1.80610 / 40.88 |  |
| 17 | even asphere | 24.186 | 22.27 | air |  |
| 18 | sphere | 71.585 | 8.77 | 1.51742 / 52.43 |  |
| 19 | sphere | -85.996 | d19 | air |  |
| 20 | sphere | 50.146 | 8.215 | 1.54072 / 47.23 |  |
| 21 | sphere | 325.944 | 5.905 | air |  |
| 22 | sphere | -66.464 | 2 | 1.84666 / 23.78 |  |
| 23 | sphere | -5402.499 | d23 | air |  |
| 24 | even asphere | -302.39 | 2.8 | 1.53116 / 56.04 |  |
| 25 | even asphere | 36.048 | 115.087 | air |  |
| 26 | even asphere | -57.279 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -2.1049 | -8.4817E-05 | -1.6727E-07 | 1.8335E-09 | 4.7369E-12 | 0 | 0 |
| 12 | 0 | -9.375E-05 | -3.1676E-07 | 2.4164E-09 | 0 | 0 | 0 |
| 16 | -1 | -9.1711E-05 | 9.9512E-08 | 2.9916E-10 | 2.4116E-12 | 0 | 0 |
| 17 | -2.1458 | -3.9947E-05 | 1.8057E-07 | 1.9727E-10 | 0 | 0 | 0 |
| 24 | 90 | -1.1945E-06 | 5.5783E-09 | 4.3827E-12 | -1.3895E-14 | 8.707E-18 | 0 |
| 25 | 0 | -2.3623E-05 | 3.0305E-08 | -4.2316E-11 | 4.4659E-14 | -3.2202E-17 | 1.0593E-20 |
| 26 | -1 | 1.1034E-07 | -4.4906E-11 | -3.662E-15 | 3.2666E-18 | -7.5941E-22 | 5.6487E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.711 | mm | 0.0148 | printed | Table 10 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 12 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 12 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.8 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.7 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
