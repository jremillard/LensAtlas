# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9645362B2/example-3
- source: US9645362B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.17
- f_number: 1.6
- half_field_deg: 73
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 16 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 105 to 222 times. 6 surfaces are aspheric. The lenses in the middle move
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

| position | d23 | d27 | d29 | d33 | d34 |
|---|---|---|---|---|---|
| 1 | 2.148 | 10.547 | 4.445 | 113.625 | -600 |
| 2 | 0.541 | 11.204 | 5.114 | 113.905 | -476.336 |
| 3 | 4.637 | 9.495 | 3.5 | 113.133 | -969.054 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 32.799 | 9.8 | 1.49700 / 81.54 |  |
| 4 | sphere | -125.875 | 0.2 | air |  |
| 5 | sphere | 33.199 | 7.2 | 1.49700 / 81.54 |  |
| 6 | sphere | -279.426 | 0.2 | air |  |
| 7 | sphere | 64.435 | 8 | 1.51633 / 64.14 |  |
| 8 | sphere | -28.94 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 73.268 | 0.2 | air |  |
| 10 | sphere | 21.61 | 6.7 | 1.51633 / 64.14 |  |
| 11 | sphere | -26.005 | 1.6 | 1.83220 / 40.10 |  |
| 12 | even asphere | 48.53 | 1 | air |  |
| 13 | sphere | 26.267 | 6.4 | 1.54814 / 45.78 |  |
| 14 | sphere | -26.267 | 0.1 | air |  |
| 15 | sphere | -54.604 | 1.2 | 1.78590 / 44.20 |  |
| 16 | sphere | 29.08 | 6.251 | air |  |
| 17 | sphere | infinity | 6.1 | air | stop |
| 18 | sphere | 182.921 | 4.6 | 1.76182 / 26.52 |  |
| 19 | sphere | -36.035 | 2.435 | air |  |
| 20 | sphere | 71.17 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 40.859 | 26.025 | air |  |
| 22 | sphere | 48.777 | 9 | 1.58913 / 61.13 |  |
| 23 | sphere | 628.17 | d23 | air |  |
| 24 | sphere | 161.53 | 7 | 1.74400 / 44.79 |  |
| 25 | sphere | -137.069 | 2.5 | air |  |
| 26 | sphere | -123.922 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | 1354.514 | d27 | air |  |
| 28 | even asphere | -130.621 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 198.616 | d29 | air |  |
| 30 | sphere | -63.407 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | 1650.129 | 12.324 | air |  |
| 32 | even asphere | -73.95 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | 193.169 | d33 | air |  |
| 34 | even asphere | -61.972 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 10.8601 | 2.366E-05 | -4.2016E-08 | 4.0629E-11 | -1.583E-12 | 0 | 0 |
| 28 | 0 | -2.8133E-05 | 2.8535E-08 | -1.4118E-12 | -5.491E-15 | 0 | 0 |
| 29 | 0 | -3.3294E-05 | 3.8307E-08 | -1.934E-11 | 5.867E-15 | 0 | 0 |
| 32 | 3.286 | 9.2013E-06 | 1.2095E-08 | -2.1197E-11 | 1.4603E-14 | -4.031E-18 | 0 |
| 33 | -1 | -1.7505E-06 | 8.416E-09 | -3.3971E-12 | -5.7594E-15 | 6.8674E-18 | -2.702E-21 |
| 34 | -1 | -2.486E-08 | 1.141E-11 | -1.3441E-14 | 2.918E-18 | -3.4938E-22 | 1.623E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.17 | mm | 0.0167 | printed | Table 7 |
| m_1 | magnification, absolute value | position 1 | 135 |  | 2.2 | printed | Table 9 |
| m_2 | magnification, absolute value | position 2 | 105 |  | 1.7 | printed | Table 9 |
| m_3 | magnification, absolute value | position 3 | 222 |  | 3.6 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 73 degrees and no size of the display. A ray that leaves
  the display parallel to the axis at a height of 13.2 mm goes to the screen at this angle, so this
  height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
