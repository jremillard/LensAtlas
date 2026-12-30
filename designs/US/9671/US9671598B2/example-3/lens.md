# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9671598B2/example-3
- source: US9671598B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.154
- f_number: 1.6
- half_field_deg: 73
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

| position | d21 | d23 | d27 | d29 | d34 |
|---|---|---|---|---|---|
| 1 | 24.532 | 3.955 | 9.142 | 9.847 | -600 |
| 2 | 24.415 | 2 | 10.254 | 10.861 | -475.698 |
| 3 | 25.047 | 6.769 | 7.714 | 8 | -974.783 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 40.191 | 8.456 | 1.49700 / 81.54 |  |
| 4 | sphere | -119.236 | 0.2 | air |  |
| 5 | sphere | 40.835 | 7.8 | 1.49700 / 81.54 |  |
| 6 | sphere | -96.666 | 0.2 | air |  |
| 7 | sphere | 44.591 | 9.6 | 1.51633 / 64.14 |  |
| 8 | sphere | -26.059 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 42.427 | 0.2 | air |  |
| 10 | sphere | 19.505 | 6.8 | 1.51633 / 64.14 |  |
| 11 | sphere | -120.03 | 1.6 | 1.85400 / 40.39 |  |
| 12 | even asphere | 39.895 | 1 | air |  |
| 13 | sphere | 26.667 | 6.4 | 1.54814 / 45.78 |  |
| 14 | sphere | -27.294 | 0.986 | air |  |
| 15 | sphere | -51.302 | 1.2 | 1.78590 / 44.20 |  |
| 16 | sphere | 31.966 | 4 | air |  |
| 17 | sphere | infinity | 5.905 | air | stop |
| 18 | sphere | 139.58 | 4.6 | 1.76182 / 26.52 |  |
| 19 | sphere | -34.639 | 3.798 | air |  |
| 20 | sphere | 66.572 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 35.7 | d21 | air |  |
| 22 | sphere | 54.749 | 8.765 | 1.58913 / 61.13 |  |
| 23 | sphere | -1483.212 | d23 | air |  |
| 24 | sphere | 460.597 | 8 | 1.65160 / 58.55 |  |
| 25 | sphere | -75.696 | 5.453 | air |  |
| 26 | sphere | -53.212 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | -119.728 | d27 | air |  |
| 28 | even asphere | -58.176 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 128.586 | d29 | air |  |
| 30 | sphere | -125.246 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | 1912.349 | 2 | air |  |
| 32 | even asphere | -78.179 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | -3823.231 | 113.625 | air |  |
| 34 | even asphere | -61.466 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 6.4461 | 2.2175E-05 | -1.6365E-08 | 7.521E-11 | -1.5183E-12 | 0 | 0 |
| 28 | 0 | -1.268E-05 | 1.8029E-08 | -1.1193E-11 | 4.8015E-15 | 0 | 0 |
| 29 | 0 | -2.2927E-05 | 2.2016E-08 | -1.5103E-11 | 6.2559E-15 | 0 | 0 |
| 32 | 3.286 | 9.5153E-06 | 1.1223E-08 | -2.0865E-11 | 1.1925E-14 | -3.0782E-18 | 0 |
| 33 | -1 | 1.5255E-06 | 1.0843E-08 | -8.3444E-12 | -1.484E-15 | 8.2465E-19 | 4.8363E-22 |
| 34 | -1 | 2.7182E-08 | -1.3766E-11 | -5.3481E-15 | 1.4526E-18 | -1.9708E-22 | 9.1483E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.154 | mm | 0.0166 | printed | Table 7 |
| m_1 | magnification, absolute value | position 1 | 133 |  | 2.1 | printed | Table 9 |
| m_2 | magnification, absolute value | position 2 | 104 |  | 1.7 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 9 calls its third position 177x. With the printed screen distance of 974.783 mm the
  magnification is 223.5. The label is taken for a misprint, so it is left out of the expected
  results.
- The table prints a half angle of view of 73 degrees and no size of the display. A ray that leaves
  the display parallel to the axis at a height of 13.2 mm goes to the screen at this angle, so this
  height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
