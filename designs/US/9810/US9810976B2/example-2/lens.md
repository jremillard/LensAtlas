# Projection system with a curved mirror, 15 lenses, f/1.6

- lens: US9810976B2/example-2
- source: US9810976B2
- example: Example 2, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.757
- f_number: 1.6
- half_field_deg: 72.7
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

| position | d19 | d24 | d27 | d29 | d30 |
|---|---|---|---|---|---|
| 1 | 11.78 | 8.016 | 18.2 | 113 | -501 |
| 2 | 12.132 | 4 | 21.454 | 113.41 | -408.855 |
| 3 | 11.42 | 12.553 | 14.5 | 112.523 | -665.888 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.97 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 34.367 | 9.2 | 1.61800 / 63.33 |  |
| 4 | sphere | -71.54 | 0.2 | air |  |
| 5 | sphere | 29.406 | 8 | 1.48749 / 70.24 |  |
| 6 | sphere | -66.556 | 1.2 | 1.80518 / 25.42 |  |
| 7 | sphere | 79.741 | 0.2 | air |  |
| 8 | sphere | 20.625 | 10.5 | 1.48749 / 70.24 |  |
| 9 | sphere | -19.048 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 36.555 | 0.4 | air |  |
| 11 | even asphere | 20.515 | 1.4 | 1.58913 / 61.15 |  |
| 12 | even asphere | 13.882 | 0.3 | air |  |
| 13 | sphere | 19.471 | 4 | 1.48749 / 70.24 |  |
| 14 | sphere | -800 | 0.451 | air |  |
| 15 | sphere | infinity | 2.385 | air | stop |
| 16 | sphere | 26.46 | 4.6 | 1.84666 / 23.78 |  |
| 17 | sphere | -56.596 | 2.599 | air |  |
| 18 | even asphere | -75.346 | 1.8 | 1.74320 / 49.29 |  |
| 19 | even asphere | 21.259 | d19 | air |  |
| 20 | sphere | 267.72 | 2 | 1.80518 / 25.42 |  |
| 21 | sphere | 39.846 | 10.8 | 1.62004 / 36.26 |  |
| 22 | sphere | -69.505 | 0.2 | air |  |
| 23 | sphere | 82.085 | 5.8 | 1.64769 / 33.79 |  |
| 24 | sphere | -242.91 | d24 | air |  |
| 25 | sphere | 56.357 | 10.5 | 1.58144 / 40.75 |  |
| 26 | sphere | -93.383 | 2 | 1.80518 / 25.42 |  |
| 27 | sphere | 93.383 | d27 | air |  |
| 28 | even asphere | -311.142 | 2.8 | 1.53116 / 56.04 |  |
| 29 | even asphere | 33.733 | d29 | air |  |
| 30 | even asphere | -53.857 | d30 | mirror |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.224 | -2.7796E-04 | 1.8104E-06 | -3.7963E-09 | 0 | 0 | 0 |
| 12 | -2.5184 | -1.8785E-04 | 1.7541E-06 | -6.753E-09 | 1.1439E-11 | 0 | 0 |
| 18 | -1 | -9E-05 | 0 | 0 | 0 | 0 | 0 |
| 19 | 0.2425 | -6.1991E-05 | 1.2108E-07 | -3.1167E-10 | 0 | 0 | 0 |
| 28 | -90 | 1.7601E-06 | -7.2288E-10 | 6.5613E-12 | -1.2369E-14 | 6.6559E-18 | 0 |
| 29 | 0 | -2.1539E-05 | 2.1299E-08 | -2.5888E-11 | 1.8274E-14 | -9.2287E-18 | 1.4615E-21 |
| 30 | -1.0313 | 4.2586E-08 | 5.7313E-11 | -6.5033E-14 | 2.1447E-17 | -3.6118E-21 | 2.4248E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.757 | mm | 0.015 | printed | Table 4 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 6 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 6 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.7 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.7 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
