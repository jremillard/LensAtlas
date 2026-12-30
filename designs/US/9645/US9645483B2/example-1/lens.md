# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9645483B2/example-1
- source: US9645483B2
- example: Example 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.152
- f_number: 1.6
- half_field_deg: 72.8
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 16 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 106 to 223 times. 6 surfaces are aspheric. The lenses in the middle move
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

| position | d23 | d25 | d27 | d29 | d34 |
|---|---|---|---|---|---|
| 1 | 4.755 | 4.352 | 9.441 | 9.605 | -600 |
| 2 | 3 | 4.525 | 9.999 | 10.637 | -477.149 |
| 3 | 7.484 | 4.077 | 8.6 | 8 | -965.647 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 37.352 | 8.37 | 1.49700 / 81.54 |  |
| 4 | sphere | -188.886 | 0.2 | air |  |
| 5 | sphere | 40.133 | 7.8 | 1.49700 / 81.54 |  |
| 6 | sphere | -107.927 | 0.2 | air |  |
| 7 | sphere | 39.972 | 9.6 | 1.51633 / 64.14 |  |
| 8 | sphere | -27.269 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 45.185 | 0.2 | air |  |
| 10 | sphere | 20.231 | 6.8 | 1.51633 / 64.14 |  |
| 11 | sphere | -50.619 | 1.6 | 1.85400 / 40.39 |  |
| 12 | even asphere | 44.398 | 1 | air |  |
| 13 | sphere | 26.711 | 6.4 | 1.54814 / 45.78 |  |
| 14 | sphere | -27.369 | 0.993 | air |  |
| 15 | sphere | -52.197 | 1.2 | 1.78590 / 44.20 |  |
| 16 | sphere | 31.38 | 4 | air |  |
| 17 | sphere | infinity | 5.983 | air | stop |
| 18 | sphere | 154.166 | 4.6 | 1.76182 / 26.52 |  |
| 19 | sphere | -33.612 | 4.417 | air |  |
| 20 | sphere | 84.073 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 39.701 | 23.679 | air |  |
| 22 | sphere | 52.874 | 9.003 | 1.58913 / 61.13 |  |
| 23 | sphere | -1797.154 | d23 | air |  |
| 24 | sphere | 503.924 | 8 | 1.65160 / 58.55 |  |
| 25 | sphere | -74.678 | d25 | air |  |
| 26 | sphere | -54.448 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | -125.972 | d27 | air |  |
| 28 | even asphere | -68.996 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 199.971 | d29 | air |  |
| 30 | sphere | -124.398 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | -2228.264 | 2 | air |  |
| 32 | even asphere | -95.654 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | 139.37 | 116 | air |  |
| 34 | even asphere | -61.338 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 8.491 | 2.381E-05 | -2.7617E-08 | 7.3583E-11 | -1.6253E-12 | 0 | 0 |
| 28 | 0 | -2.2316E-05 | 2.2734E-08 | -4.5621E-13 | -3.2241E-15 | 0 | 0 |
| 29 | 0 | -2.7067E-05 | 2.7682E-08 | -1.3421E-11 | 4.8281E-15 | 0 | 0 |
| 32 | 3.286 | 7.8719E-06 | 7.6243E-09 | -1.773E-11 | 1.183E-14 | -3.5862E-18 | 0 |
| 33 | -1 | -4.1533E-06 | 1.402E-08 | -1.4527E-11 | 3.9283E-15 | 6.4862E-19 | -4.7423E-22 |
| 34 | -1 | 2.152E-08 | -1.6548E-11 | -3.9293E-15 | 1.1016E-18 | -1.6702E-22 | 8.8464E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.152 | mm | 0.0166 | printed | Table 1 |
| m_1 | magnification, absolute value | position 1 | 135 |  | 2.2 | printed | Table 3 |
| m_2 | magnification, absolute value | position 2 | 106 |  | 1.7 | printed | Table 3 |
| m_3 | magnification, absolute value | position 3 | 223 |  | 3.6 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.8 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 13.2 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
