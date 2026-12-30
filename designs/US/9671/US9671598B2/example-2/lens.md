# Projection system with a curved mirror, 16 lenses, f/1.6

- lens: US9671598B2/example-2
- source: US9671598B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.148
- f_number: 1.6
- half_field_deg: 72.9
- numerical_aperture: 0.313
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system". 16 lenses make a real image of the display. A concave aspheric mirror behind them
enlarges it on the screen, 104 to 177 times. 7 surfaces are aspheric. The lenses in the middle move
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

| position | d23 | d25 | d29 | d34 |
|---|---|---|---|---|
| 1 | 2.579 | 6.813 | 12.151 | -600 |
| 2 | 1.5 | 6.782 | 13.261 | -476.47 |
| 3 | 3.678 | 6.866 | 11 | -785.931 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.908 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 39.984 | 7.2 | 1.49700 / 81.54 |  |
| 4 | sphere | -256.956 | 0.2 | air |  |
| 5 | sphere | 36.736 | 7.8 | 1.49700 / 81.54 |  |
| 6 | sphere | -143.091 | 0.2 | air |  |
| 7 | sphere | 30.059 | 9.2 | 1.48749 / 70.24 |  |
| 8 | sphere | -35.819 | 1.2 | 1.90366 / 31.31 |  |
| 9 | sphere | 26.069 | 0.1 | air |  |
| 10 | sphere | 17.177 | 7.5 | 1.48749 / 70.24 |  |
| 11 | sphere | -343.444 | 0.1 | air |  |
| 12 | even asphere | 122.605 | 1.6 | 1.74320 / 49.29 |  |
| 13 | even asphere | 30.892 | 0.1 | air |  |
| 14 | sphere | 18.654 | 8 | 1.53172 / 48.84 |  |
| 15 | sphere | -16.479 | 1.2 | 1.79952 / 42.22 |  |
| 16 | sphere | 35.2 | 4 | air |  |
| 17 | sphere | infinity | 2.948 | air | stop |
| 18 | sphere | 172.3 | 4.2 | 1.76182 / 26.52 |  |
| 19 | sphere | -28.583 | 5.164 | air |  |
| 20 | sphere | 63.999 | 1.4 | 1.79952 / 42.22 |  |
| 21 | sphere | 38.677 | 24.618 | air |  |
| 22 | sphere | 65.57 | 8.5 | 1.58913 / 61.13 |  |
| 23 | sphere | -844.941 | d23 | air |  |
| 24 | sphere | 97.751 | 9 | 1.69680 / 55.53 |  |
| 25 | sphere | -125.923 | d25 | air |  |
| 26 | sphere | -78.557 | 2.5 | 1.80518 / 25.42 |  |
| 27 | sphere | -411.47 | 8.083 | air |  |
| 28 | even asphere | -70.27 | 3.5 | 1.53116 / 56.04 |  |
| 29 | even asphere | 316.685 | d29 | air |  |
| 30 | sphere | -78.342 | 2.8 | 1.80518 / 25.42 |  |
| 31 | sphere | -285.36 | 2 | air |  |
| 32 | even asphere | -80.937 | 3.5 | 1.53116 / 56.04 |  |
| 33 | even asphere | 118.799 | 118.535 | air |  |
| 34 | even asphere | -63.897 | d34 | mirror |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 41.7552 | -3.115E-05 | 4.744E-07 | -2.7695E-09 | 1.1259E-11 | -1.9427E-14 | 0 |
| 13 | 5.0559 | -1.7738E-05 | 4.6868E-07 | -3.0405E-09 | 1.1757E-11 | -2.5631E-14 | 0 |
| 28 | 0 | -1.8992E-05 | 2.1986E-08 | -3.8853E-12 | -4.0246E-15 | 0 | 0 |
| 29 | 0 | -2.2802E-05 | 2.2365E-08 | -7.5936E-12 | 0 | 0 | 0 |
| 32 | 3.286 | 2.406E-06 | 3.9245E-09 | 4.4949E-12 | -1.3592E-14 | 7.5488E-18 | 0 |
| 33 | -1 | -1.0274E-05 | 1.6113E-08 | -1.7475E-11 | 1.4398E-14 | -1.0369E-17 | 3.8391E-21 |
| 34 | -1 | 1.5584E-08 | -2.7437E-11 | 2.7366E-15 | -4.9253E-19 | 3.8224E-23 | -2.0614E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 4.148 | mm | 0.0166 | printed | Table 4 |
| m_1 | magnification, absolute value | position 1 | 133 |  | 2.1 | printed | Table 6 |
| m_2 | magnification, absolute value | position 2 | 104 |  | 1.7 | printed | Table 6 |
| m_3 | magnification, absolute value | position 3 | 177 |  | 2.8 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 has the mark of an aspheric surface, but the table of aspheric terms has no line for
  it. It is a sphere here, as in the other examples. The picture is sharp.
- The table prints a half angle of view of 72.9 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 13.2 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
