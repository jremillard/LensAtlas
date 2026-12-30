# Projection system with a curved mirror, 13 lenses, f/1.6

- lens: US9798125B2/example-3
- source: US9798125B2
- example: Example 3, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.719
- f_number: 1.6
- half_field_deg: 72.9
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system and projector". 13 lenses make a real image of the display. A concave aspheric mirror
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
- Stop: surface 15.
- Numerical aperture at the object 0.313.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness behind the mirror.

| position | d21 | d24 | d26 | d27 |
|---|---|---|---|---|
| 1 | 7.485 | 15.115 | 114.442 | -501 |
| 2 | 4 | 18.271 | 114.771 | -407.448 |
| 3 | 11.432 | 11.5 | 114.11 | -667.954 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.91 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 26.305 | 9.6 | 1.49700 / 81.54 |  |
| 4 | sphere | -124.322 | 0.2 | air |  |
| 5 | sphere | 26.243 | 7 | 1.49700 / 81.54 |  |
| 6 | sphere | infinity | 1.2 | 1.84666 / 23.78 |  |
| 7 | sphere | 64.519 | 0.2 | air |  |
| 8 | sphere | 23.856 | 10.5 | 1.48749 / 70.24 |  |
| 9 | sphere | -18.49 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 89.894 | 0.2 | air |  |
| 11 | even asphere | 41.453 | 1.4 | 1.73077 / 40.51 |  |
| 12 | even asphere | 27.051 | 0.2 | air |  |
| 13 | sphere | 20.658 | 3 | 1.48749 / 70.24 |  |
| 14 | sphere | 53.969 | 5.782 | air |  |
| 15 | sphere | infinity | 3.5 | air | stop |
| 16 | sphere | 38.464 | 4.2 | 1.84666 / 23.78 |  |
| 17 | sphere | -53.454 | 3.4 | air |  |
| 18 | even asphere | 1826.548 | 1.8 | 1.74320 / 49.29 |  |
| 19 | even asphere | 22.758 | 17.366 | air |  |
| 20 | sphere | 62.006 | 8.5 | 1.62041 / 60.29 |  |
| 21 | sphere | -162.289 | d21 | air |  |
| 22 | sphere | 65.063 | 12.5 | 1.60342 / 38.03 |  |
| 23 | sphere | -66.874 | 2 | 1.84666 / 23.78 |  |
| 24 | sphere | 117.229 | d24 | air |  |
| 25 | even asphere | -302.516 | 2.8 | 1.53116 / 56.04 |  |
| 26 | even asphere | 34.186 | d26 | air |  |
| 27 | even asphere | -55.16 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 1.568 | -1.8462E-04 | 1.0795E-06 | -8.9307E-10 | 0 | 0 | 0 |
| 12 | -1.3 | -1.4552E-04 | 1.2026E-06 | -2.8852E-09 | 7.1787E-12 | 0 | 0 |
| 18 | -1 | -4.9287E-05 | 0 | 0 | 0 | 0 | 0 |
| 19 | -0.88 | -2.1276E-05 | 2.3023E-08 | 3.4187E-11 | 0 | 0 | 0 |
| 25 | 90 | 5.2778E-06 | 3.5342E-10 | 6.886E-12 | -1.5465E-14 | 8.707E-18 | 0 |
| 26 | 0 | -1.9738E-05 | 2.4506E-08 | -3.2514E-11 | 3.3868E-14 | -2.7739E-17 | 9.7163E-21 |
| 27 | -1 | 1.6556E-07 | -7.4646E-11 | 9.9551E-15 | -7.2864E-19 | -1.4931E-22 | 1.8865E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.719 | mm | 0.0149 | printed | Table 7 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 9 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 9 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.9 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.7 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
