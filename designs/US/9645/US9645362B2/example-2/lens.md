# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9645362B2/example-2
- source: US9645362B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.171
- f_number: 1.6
- half_field_deg: 72.9
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 16 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 105 to 178 times. 6 surfaces are aspheric. The lenses in the middle move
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

| position | d23 | d26 | d30 | d33 |
|---|---|---|---|---|
| 1 | 6.678 | 8.961 | 3.403 | -600 |
| 2 | 4 | 10.793 | 4.248 | -478.094 |
| 3 | 9.332 | 7.163 | 2.546 | -782.728 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 35.294 | 9.8 | 1.49700 / 81.54 |  |
| 4 | sphere | -85.567 | 0.2 | air |  |
| 5 | sphere | 33.124 | 7.2 | 1.49700 / 81.54 |  |
| 6 | sphere | -301.905 | 0.2 | air |  |
| 7 | sphere | 64.998 | 8 | 1.51633 / 64.14 |  |
| 8 | sphere | -27.374 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 61.009 | 0.2 | air |  |
| 10 | sphere | 21.894 | 6.7 | 1.51633 / 64.14 |  |
| 11 | sphere | -30.792 | 1.6 | 1.83220 / 40.10 |  |
| 12 | even asphere | 48.42 | 1 | air |  |
| 13 | sphere | 26.724 | 6.4 | 1.54814 / 45.78 |  |
| 14 | sphere | -26.724 | 0.615 | air |  |
| 15 | sphere | -59.344 | 1.2 | 1.78590 / 44.20 |  |
| 16 | sphere | 29.247 | 5.419 | air |  |
| 17 | sphere | infinity | 6.1 | air | stop |
| 18 | sphere | 158.188 | 4.6 | 1.76182 / 26.52 |  |
| 19 | sphere | -35.477 | 4.3 | air |  |
| 20 | sphere | 67.005 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 37.995 | 24.589 | air |  |
| 22 | sphere | 48.661 | 9 | 1.60311 / 60.64 |  |
| 23 | sphere | 473.356 | d23 | air |  |
| 24 | sphere | -600.814 | 7 | 1.62299 / 58.16 |  |
| 25 | sphere | -68.918 | 2.5 | 1.80518 / 25.42 |  |
| 26 | sphere | -119.549 | d26 | air |  |
| 27 | even asphere | -245.455 | 3.5 | 1.53116 / 56.04 |  |
| 28 | even asphere | 117.002 | 12.147 | air |  |
| 29 | sphere | -49.204 | 2.8 | 1.80518 / 25.42 |  |
| 30 | sphere | -155.067 | d30 | air |  |
| 31 | even asphere | -74.3 | 3.5 | 1.53116 / 56.04 |  |
| 32 | even asphere | 148.695 | 114.289 | air |  |
| 33 | even asphere | -62.079 | d33 | mirror |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 10.7205 | 2.2599E-05 | -3.6917E-08 | 5.2139E-11 | -1.583E-12 | 0 | 0 |
| 27 | 0 | -3.0294E-05 | 2.4795E-08 | 3.5116E-12 | -5.491E-15 | 0 | 0 |
| 28 | 0 | -3.4688E-05 | 3.3814E-08 | -1.484E-11 | 5.867E-15 | 0 | 0 |
| 31 | 3.286 | 9.4048E-06 | 1.0286E-08 | -2.0983E-11 | 1.5102E-14 | -3.9051E-18 | 0 |
| 32 | -1 | -4.2315E-06 | 1.203E-08 | -7.5394E-12 | -5.859E-15 | 9.2843E-18 | -3.4672E-21 |
| 33 | -1 | -3.5735E-08 | 8.1044E-12 | -1.1988E-14 | 2.6318E-18 | -3.3105E-22 | 1.623E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.171 | mm | 0.0167 | printed | Table 4 |
| m_1 | magnification, absolute value | position 1 | 134 |  | 2.1 | printed | Table 6 |
| m_2 | magnification, absolute value | position 2 | 105 |  | 1.7 | printed | Table 6 |
| m_3 | magnification, absolute value | position 3 | 178 |  | 2.8 | printed | Table 6 |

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
