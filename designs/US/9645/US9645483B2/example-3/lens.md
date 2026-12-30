# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9645483B2/example-3
- source: US9645483B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.206
- f_number: 1.6
- half_field_deg: 72.7
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 16 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 104 to 177 times. 6 surfaces are aspheric. The lenses in the middle move
for focusing. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.4 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.313.
- Fields, object height in mm as (x, y): (0, 4.4), (0, 8.8), (0, 13.2).
- Image: the screen, at the last thickness behind the mirror.

| position | d23 | d29 | d34 |
|---|---|---|---|
| 1 | 8.696 | 8.926 | -600 |
| 2 | 7.698 | 9.924 | -476.302 |
| 3 | 9.622 | 8 | -785.769 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 35.306 | 7.6 | 1.49700 / 81.54 |  |
| 4 | sphere | -2689.959 | 0.2 | air |  |
| 5 | sphere | 41.762 | 7.8 | 1.49700 / 81.54 |  |
| 6 | sphere | -91.462 | 0.2 | air |  |
| 7 | sphere | 49.537 | 9.8 | 1.51633 / 64.14 |  |
| 8 | sphere | -27.051 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 86.751 | 0.2 | air |  |
| 10 | sphere | 20.529 | 8 | 1.51633 / 64.14 |  |
| 11 | sphere | -30.111 | 1.6 | 1.85400 / 40.39 |  |
| 12 | even asphere | 44.293 | 1 | air |  |
| 13 | sphere | 27.026 | 6.4 | 1.58144 / 40.75 |  |
| 14 | sphere | -27.026 | 0.811 | air |  |
| 15 | sphere | -70.978 | 1.2 | 1.79952 / 42.22 |  |
| 16 | sphere | 28.028 | 5.386 | air |  |
| 17 | sphere | infinity | 5.298 | air | stop |
| 18 | sphere | 123.093 | 4.5 | 1.76182 / 26.52 |  |
| 19 | sphere | -37.022 | 3.8 | air |  |
| 20 | sphere | 253.994 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 49.571 | 21.434 | air |  |
| 22 | sphere | 63.145 | 8.4 | 1.58913 / 61.13 |  |
| 23 | sphere | -3480.687 | d23 | air |  |
| 24 | sphere | 51.784 | 8.2 | 1.69680 / 55.53 |  |
| 25 | sphere | 186.419 | 3.141 | air |  |
| 26 | sphere | -659.015 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | 114.517 | 8.926 | air |  |
| 28 | even asphere | 64.883 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 35.333 | d29 | air |  |
| 30 | sphere | -126.413 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | -1094.597 | 1.5 | air |  |
| 32 | even asphere | -71.028 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | 159.558 | 114.774 | air |  |
| 34 | even asphere | -61.447 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 8.41675 | 2.4683E-05 | -3.858E-08 | 6.2209E-11 | -1.6444E-12 | 0 | 0 |
| 28 | 0 | -4.0508E-05 | 2.9622E-08 | 7.6834E-13 | -3.7931E-15 | 0 | 0 |
| 29 | 0 | -4.7806E-05 | 4.2065E-08 | -2.1762E-11 | 6.5405E-15 | 0 | 0 |
| 32 | 3.28595 | 8.8431E-06 | 1.249E-08 | -2.5368E-11 | 1.7557E-14 | -4.0703E-18 | 0 |
| 33 | -1 | -5.2935E-06 | 1.5827E-08 | -1.0208E-11 | -1.0683E-14 | 1.592E-17 | -5.8862E-21 |
| 34 | -1 | 6.7248E-09 | -7.8333E-12 | -9.0366E-15 | 2.5943E-18 | -3.8814E-22 | 2.1585E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.206 | mm | 0.0168 | printed | Table 7 |
| m_1 | magnification, absolute value | position 1 | 133 |  | 2.1 | printed | Table 9 |
| m_2 | magnification, absolute value | position 2 | 104 |  | 1.7 | printed | Table 9 |
| m_3 | magnification, absolute value | position 3 | 177 |  | 2.8 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.7 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 13.2 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
