# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9671598B2/example-1
- source: US9671598B2
- example: Example 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.198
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

| position | d23 | d25 | d27 | d29 | d34 |
|---|---|---|---|---|---|
| 1 | 4.692 | 4.291 | 9.61 | 9.12 | -600 |
| 2 | 3 | 4.46 | 10.03 | 10.225 | -477.42 |
| 3 | 6.368 | 4.135 | 9.212 | 8 | -784.12 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 36.468 | 7.2 | 1.49700 / 81.54 |  |
| 4 | sphere | -749.16 | 0.2 | air |  |
| 5 | sphere | 43.474 | 7.8 | 1.49700 / 81.54 |  |
| 6 | sphere | -81.067 | 0.2 | air |  |
| 7 | sphere | 40.686 | 9.6 | 1.51633 / 64.14 |  |
| 8 | sphere | -26.047 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 50.879 | 0.2 | air |  |
| 10 | sphere | 20.617 | 6.8 | 1.51633 / 64.14 |  |
| 11 | sphere | -51.334 | 1.6 | 1.85400 / 40.39 |  |
| 12 | even asphere | 47.828 | 1 | air |  |
| 13 | sphere | 27.572 | 6.4 | 1.54814 / 45.78 |  |
| 14 | sphere | -27.572 | 0.967 | air |  |
| 15 | sphere | -59.872 | 1.2 | 1.78590 / 44.20 |  |
| 16 | sphere | 30.662 | 4 | air |  |
| 17 | sphere | infinity | 6.661 | air | stop |
| 18 | sphere | 154.078 | 4.6 | 1.76182 / 26.52 |  |
| 19 | sphere | -34.791 | 4.201 | air |  |
| 20 | sphere | 69.233 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 37.52 | 25.172 | air |  |
| 22 | sphere | 50.763 | 8.2 | 1.58913 / 61.13 |  |
| 23 | sphere | 261.834 | d23 | air |  |
| 24 | sphere | 257.567 | 8 | 1.65160 / 58.55 |  |
| 25 | sphere | -86.576 | d25 | air |  |
| 26 | sphere | -65.44 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | -202.755 | d27 | air |  |
| 28 | even asphere | -83.004 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 160.357 | d29 | air |  |
| 30 | sphere | -223.59 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | 340.269 | 2 | air |  |
| 32 | even asphere | -91.539 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | 136.964 | 116 | air |  |
| 34 | even asphere | -63.286 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 10.005 | 2.3741E-05 | -2.6694E-08 | 7.3594E-11 | -1.531E-12 | 0 | 0 |
| 28 | 0 | -2.3502E-05 | 2.2486E-08 | 9.1144E-13 | -4.2273E-15 | 0 | 0 |
| 29 | 0 | -2.7373E-05 | 2.772E-08 | -1.2563E-11 | 4.2123E-15 | 0 | 0 |
| 32 | 3.286 | 7.9229E-06 | 8.1486E-09 | -1.7567E-11 | 1.1751E-14 | -3.4034E-18 | 0 |
| 33 | -1 | -4.4919E-06 | 1.4099E-08 | -1.4126E-11 | 4.2322E-15 | 4.7746E-19 | -5.0527E-22 |
| 34 | -1 | -4.0047E-09 | -1.1966E-11 | -4.0663E-15 | 1.0653E-18 | -1.5807E-22 | 8.2232E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.198 | mm | 0.0168 | printed | Table 1 |
| m_1 | magnification, absolute value | position 1 | 133 |  | 2.1 | printed | Table 3 |
| m_2 | magnification, absolute value | position 2 | 104 |  | 1.7 | printed | Table 3 |
| m_3 | magnification, absolute value | position 3 | 177 |  | 2.8 | printed | Table 3 |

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
