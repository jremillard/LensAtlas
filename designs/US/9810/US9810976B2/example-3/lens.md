# Projection system with a curved mirror, 15 lenses, f/1.6

- lens: US9810976B2/example-3
- source: US9810976B2
- example: Example 3, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.753
- f_number: 1.6
- half_field_deg: 72.6
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 15 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 100 to 169 times. 7 surfaces are aspheric. The lenses in the middle move
for focusing. All surfaces share one axis.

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

| position | d20 | d24 | d27 | d29 | d30 |
|---|---|---|---|---|---|
| 1 | 19.369 | 6.22 | 16.086 | 114 | -501 |
| 2 | 19.836 | 4 | 17.633 | 114.205 | -410.608 |
| 3 | 19.135 | 8.423 | 14.5 | 113.617 | -666.363 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.97 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 30.324 | 9.2 | 1.49700 / 81.54 |  |
| 4 | sphere | -71.284 | 0.2 | air |  |
| 5 | sphere | 26.206 | 8 | 1.48749 / 70.24 |  |
| 6 | sphere | -334.183 | 1.2 | 1.80518 / 25.42 |  |
| 7 | sphere | 41.952 | 0.2 | air |  |
| 8 | sphere | 21.564 | 10.5 | 1.51633 / 64.14 |  |
| 9 | sphere | -20.465 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 107.431 | 0.4 | air |  |
| 11 | even asphere | 28.721 | 1.4 | 1.58913 / 61.15 |  |
| 12 | even asphere | 17.727 | 0.3 | air |  |
| 13 | sphere | 16.458 | 4 | 1.48749 / 70.24 |  |
| 14 | sphere | 62.093 | 3.825 | air |  |
| 15 | sphere | infinity | 0.1 | air | stop |
| 16 | sphere | 24.772 | 4.6 | 1.80518 / 25.42 |  |
| 17 | sphere | -38.76 | 1.8 | 1.72000 / 50.23 |  |
| 18 | sphere | 31.098 | 3.085 | air |  |
| 19 | even asphere | -34.966 | 1 | 1.80610 / 40.88 |  |
| 20 | even asphere | -79.856 | d20 | air |  |
| 21 | sphere | 415.184 | 4.2 | 1.62004 / 36.26 |  |
| 22 | sphere | -91.821 | 0.2 | air |  |
| 23 | sphere | 115.177 | 5.145 | 1.49700 / 81.54 |  |
| 24 | sphere | -142.461 | d24 | air |  |
| 25 | sphere | 46.248 | 11.5 | 1.58144 / 40.75 |  |
| 26 | sphere | -81.203 | 2 | 1.80518 / 25.42 |  |
| 27 | sphere | 81.203 | d27 | air |  |
| 28 | even asphere | -48.237 | 2.8 | 1.53116 / 56.04 |  |
| 29 | even asphere | 56.594 | d29 | air |  |
| 30 | even asphere | -54.61 | d30 | mirror |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 3.8417 | -2.9555E-04 | 1.772E-06 | -5.4969E-09 | 0 | 0 | 0 |
| 12 | -1.2392 | -2.4315E-04 | 2.0834E-06 | -8.7043E-09 | 1.2324E-11 | 0 | 0 |
| 19 | 1 | -6.3421E-05 | -2.8492E-07 | 2.2387E-10 | 0 | 0 | 0 |
| 20 | 0 | -1.4309E-05 | -5.9025E-08 | 1.7127E-09 | 0 | 0 | 0 |
| 28 | -12.8176 | -1.7791E-05 | 3.5018E-08 | -5.8774E-11 | 4.5182E-14 | -1.6494E-17 | 0 |
| 29 | 0 | -2.6459E-05 | 3.8735E-08 | -6.474E-11 | 6.8251E-14 | -4.3252E-17 | 1.2169E-20 |
| 30 | -0.9784 | 5.6039E-08 | 4.6814E-11 | -5.9371E-14 | 2.0499E-17 | -3.633E-21 | 2.5799E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.753 | mm | 0.015 | printed | Table 7 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 9 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 9 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.6 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.7 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
