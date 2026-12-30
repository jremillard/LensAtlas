# Projection system with a curved mirror, 15 lenses, f/1.6

- lens: US9810976B2/example-1
- source: US9810976B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.753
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
| 1 | 13.506 | 6.445 | 16.2 | 110 | -501 |
| 2 | 13.945 | 4 | 17.836 | 110.369 | -409.99 |
| 3 | 13.203 | 8.916 | 14.5 | 109.532 | -666.138 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.97 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 29.749 | 9.2 | 1.61800 / 63.33 |  |
| 4 | sphere | -90.854 | 0.2 | air |  |
| 5 | sphere | 31.147 | 8 | 1.49700 / 81.54 |  |
| 6 | sphere | -46.319 | 1.2 | 1.80518 / 25.42 |  |
| 7 | sphere | 115.301 | 0.2 | air |  |
| 8 | sphere | 21.01 | 10.5 | 1.48749 / 70.24 |  |
| 9 | sphere | -18.367 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 40.142 | 0.4 | air |  |
| 11 | even asphere | 22.722 | 1.4 | 1.58913 / 61.15 |  |
| 12 | even asphere | 14.117 | 0.3 | air |  |
| 13 | sphere | 19.166 | 4 | 1.48749 / 70.24 |  |
| 14 | sphere | 223.258 | 0.671 | air |  |
| 15 | sphere | infinity | 3.142 | air | stop |
| 16 | sphere | 26.258 | 4.6 | 1.84666 / 23.78 |  |
| 17 | sphere | -52.237 | 2.067 | air |  |
| 18 | even asphere | -101.023 | 1.8 | 1.74320 / 49.29 |  |
| 19 | even asphere | 20.505 | d19 | air |  |
| 20 | sphere | 198.906 | 4.2 | 1.64769 / 33.79 |  |
| 21 | sphere | -105.554 | 0.2 | air |  |
| 22 | sphere | 82.236 | 10.8 | 1.62004 / 36.26 |  |
| 23 | sphere | -32.21 | 2 | 1.80518 / 25.42 |  |
| 24 | sphere | -127.875 | d24 | air |  |
| 25 | sphere | 47.079 | 11.5 | 1.58144 / 40.75 |  |
| 26 | sphere | -83.369 | 2 | 1.80518 / 25.42 |  |
| 27 | sphere | 83.369 | d27 | air |  |
| 28 | even asphere | -146.264 | 2.8 | 1.53116 / 56.04 |  |
| 29 | even asphere | 35.005 | d29 | air |  |
| 30 | even asphere | -54.303 | d30 | mirror |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -1.4162 | -3.1275E-04 | 2.148E-06 | -4.7918E-09 | 0 | 0 | 0 |
| 12 | -1.9911 | -2.5613E-04 | 2.3305E-06 | -9.621E-09 | 1.5979E-11 | 0 | 0 |
| 18 | -1 | -8.9299E-05 | 0 | 0 | 0 | 0 | 0 |
| 19 | 0.6743 | -7.5262E-05 | 1.0469E-07 | -5.4544E-10 | 0 | 0 | 0 |
| 28 | -104.8836 | -1.3716E-05 | 2.6918E-08 | -3.8636E-11 | 2.1555E-14 | -6.2068E-18 | 0 |
| 29 | 0 | -3.3687E-05 | 4.9222E-08 | -7.9903E-11 | 7.8149E-14 | -4.7186E-17 | 1.213E-20 |
| 30 | -0.9865 | 5.6413E-08 | 3.8062E-11 | -5.3064E-14 | 1.7923E-17 | -3.1309E-21 | 2.1598E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.753 | mm | 0.015 | printed | Table 1 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 3 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 3 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 3 |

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
