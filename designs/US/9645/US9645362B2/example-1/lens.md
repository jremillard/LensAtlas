# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9645362B2/example-1
- source: US9645362B2
- example: Example 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.15
- f_number: 1.6
- half_field_deg: 72.9
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 16 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 106 to 179 times. 7 surfaces are aspheric. The lenses in the middle move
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

| position | d21 | d23 | d25 | d29 | d34 |
|---|---|---|---|---|---|
| 1 | 23.996 | 2.753 | 6.845 | 12.105 | -600 |
| 2 | 24.133 | 1.5 | 6.831 | 13.234 | -477.35 |
| 3 | 23.834 | 3.999 | 6.866 | 11 | -783.927 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 40.014 | 7.2 | 1.49700 / 81.54 |  |
| 4 | sphere | -255.649 | 0.2 | air |  |
| 5 | sphere | 36.347 | 7.8 | 1.49700 / 81.54 |  |
| 6 | sphere | -152.931 | 0.2 | air |  |
| 7 | sphere | 29.838 | 9.2 | 1.48749 / 70.24 |  |
| 8 | sphere | -37.003 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 26.317 | 0.1 | air |  |
| 10 | sphere | 16.951 | 7.5 | 1.48749 / 70.24 |  |
| 11 | sphere | -838.804 | 0.1 | air |  |
| 12 | even asphere | 113.564 | 1.6 | 1.74320 / 49.29 |  |
| 13 | even asphere | 30 | 0.1 | air |  |
| 14 | sphere | 18.311 | 8 | 1.53172 / 48.84 |  |
| 15 | sphere | -16.68 | 1.2 | 1.79952 / 42.22 |  |
| 16 | sphere | 34.631 | 4 | air |  |
| 17 | sphere | infinity | 3.28 | air | stop |
| 18 | sphere | 172.34 | 4.2 | 1.76182 / 26.52 |  |
| 19 | sphere | -28.82 | 5.137 | air |  |
| 20 | sphere | 65.966 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 38.454 | d21 | air |  |
| 22 | sphere | 65.125 | 8.5 | 1.58913 / 61.13 |  |
| 23 | sphere | -573.281 | d23 | air |  |
| 24 | sphere | 94.051 | 9 | 1.69680 / 55.53 |  |
| 25 | sphere | -132.718 | d25 | air |  |
| 26 | sphere | -78.738 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | -416.408 | 6.327 | air |  |
| 28 | even asphere | -96.291 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 187.907 | d29 | air |  |
| 30 | sphere | -81.006 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | -345.99 | 2.5 | air |  |
| 32 | even asphere | -78.832 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | 110.871 | 120 | air |  |
| 34 | even asphere | -63.642 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 41.7552 | -2.7588E-05 | 4.4936E-07 | -2.7734E-09 | 1.1565E-11 | -2.0673E-14 | 0 |
| 13 | 4.8011 | -1.1587E-05 | 4.5419E-07 | -3.0749E-09 | 1.2463E-11 | -2.7707E-14 | 0 |
| 28 | 0 | -1.7926E-05 | 2.4112E-08 | -8.4914E-12 | -2.1642E-15 | 0 | 0 |
| 29 | 0 | -2.114E-05 | 2.3908E-08 | -9.6403E-12 | 0 | 0 | 0 |
| 32 | 3.286 | 2.8102E-06 | 4.2059E-09 | 4.2001E-12 | -1.3317E-14 | 7.4306E-18 | 0 |
| 33 | -1 | -1.0542E-05 | 1.5971E-08 | -1.732E-11 | 1.4535E-14 | -1.0344E-17 | 3.7595E-21 |
| 34 | -1 | 2.4351E-08 | -2.8251E-11 | 2.8195E-15 | -4.9422E-19 | 3.9175E-23 | -2.1047E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.15 | mm | 0.0166 | printed | Table 1 |
| m_1 | magnification, absolute value | position 1 | 135 |  | 2.2 | printed | Table 3 |
| m_2 | magnification, absolute value | position 2 | 106 |  | 1.7 | printed | Table 3 |
| m_3 | magnification, absolute value | position 3 | 179 |  | 2.9 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.9 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 13.2 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
