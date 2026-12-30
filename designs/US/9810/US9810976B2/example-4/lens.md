# Projection system with a curved mirror, 15 lenses, f/1.6

- lens: US9810976B2/example-4
- source: US9810976B2
- example: Example 4, in text.md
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

| position | d19 | d24 | d28 | d30 | d31 |
|---|---|---|---|---|---|
| 1 | 14.163 | 7.258 | 13.838 | 112.362 | -501 |
| 2 | 15.223 | 4 | 15.762 | 112.637 | -412.661 |
| 3 | 13.108 | 11.119 | 11.5 | 111.895 | -661.96 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.91 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 28.94 | 9.6 | 1.49700 / 81.54 |  |
| 4 | sphere | -72.351 | 0.2 | air |  |
| 5 | sphere | 28.008 | 7.6 | 1.49700 / 81.54 |  |
| 6 | sphere | -80.728 | 1.2 | 1.80518 / 25.42 |  |
| 7 | sphere | 84.182 | 0.2 | air |  |
| 8 | sphere | 23.162 | 10.5 | 1.51633 / 64.14 |  |
| 9 | sphere | -18.39 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 49.861 | 0.2 | air |  |
| 11 | even asphere | 22.232 | 1.4 | 1.58913 / 61.15 |  |
| 12 | even asphere | 14.512 | 0.5 | air |  |
| 13 | sphere | 18.701 | 4 | 1.48749 / 70.24 |  |
| 14 | sphere | 85.78 | 2.5 | air |  |
| 15 | sphere | infinity | 2.657 | air | stop |
| 16 | sphere | 26.255 | 4.2 | 1.84666 / 23.78 |  |
| 17 | sphere | -72.326 | 2.805 | air |  |
| 18 | even asphere | -285.961 | 1.8 | 1.74320 / 49.29 |  |
| 19 | even asphere | 20.094 | d19 | air |  |
| 20 | sphere | 294.948 | 3.8 | 1.76182 / 26.52 |  |
| 21 | sphere | -185.552 | 0.2 | air |  |
| 22 | sphere | 88.771 | 11.7 | 1.65412 / 39.68 |  |
| 23 | sphere | -32.587 | 2 | 1.80518 / 25.42 |  |
| 24 | sphere | -207.713 | d24 | air |  |
| 25 | sphere | 47.462 | 11 | 1.58144 / 40.75 |  |
| 26 | sphere | -286.51 | 1.907 | air |  |
| 27 | sphere | -162.79 | 2 | 1.80518 / 25.42 |  |
| 28 | sphere | 86.542 | d28 | air |  |
| 29 | even asphere | 278 | 2.8 | 1.53116 / 56.04 |  |
| 30 | even asphere | 32.79 | d30 | air |  |
| 31 | even asphere | -53.401 | d31 | mirror |  |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 1.8918 | -3.2189E-04 | 1.7484E-06 | -4.3348E-09 | 0 | 0 | 0 |
| 12 | -1.7155 | -2.4569E-04 | 2.0775E-06 | -8.0954E-09 | 1.6529E-11 | 0 | 0 |
| 18 | -1 | -9E-05 | 0 | 0 | 0 | 0 | 0 |
| 19 | -0.5794 | -5.2934E-05 | 1.0377E-07 | -1.8067E-10 | 0 | 0 | 0 |
| 29 | 90 | -6.9308E-06 | 2.1311E-08 | -4.1442E-11 | 3.8427E-14 | -1.672E-17 | 0 |
| 30 | 0 | -2.8334E-05 | 3.9541E-08 | -6.2687E-11 | 5.534E-14 | -2.6577E-17 | 2.7658E-21 |
| 31 | -0.9858 | 1.108E-07 | 3.6232E-11 | -6.1654E-14 | 2.2886E-17 | -4.233E-21 | 3.0644E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.757 | mm | 0.015 | printed | Table 10 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 12 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 12 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 12 |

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
