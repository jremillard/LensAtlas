# Projection system with a curved mirror, 12 lenses, f/1.8

- lens: US9798125B2/example-2
- source: US9798125B2
- example: Example 2, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.7
- f_number: 1.8
- half_field_deg: 72.9
- numerical_aperture: 0.278
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system and projector". 12 lenses make a real image of the display. A concave aspheric mirror
behind them enlarges it on the screen, 100 to 168 times. 5 surfaces are aspheric. The lenses in the
middle move for focusing. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.5 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.278.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.6).
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d19 | d23 | d25 | d26 |
|---|---|---|---|---|---|
| 1 | 18.574 | 2.866 | 6.346 | 117.267 | -501 |
| 2 | 18.393 | 1.5 | 7.659 | 117.501 | -408.653 |
| 3 | 18.82 | 4.214 | 5 | 117.019 | -665.822 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.97 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 39.579 | 8 | 1.61800 / 63.33 |  |
| 4 | sphere | -43.561 | 0.2 | air |  |
| 5 | sphere | 37.875 | 8 | 1.49700 / 81.54 |  |
| 6 | sphere | -25.657 | 1.2 | 1.90366 / 31.31 |  |
| 7 | sphere | -509.72 | 0.2 | air |  |
| 8 | sphere | 36.328 | 5.6 | 1.48749 / 70.24 |  |
| 9 | sphere | -29.124 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 35.096 | 0.2 | air |  |
| 11 | sphere | 18.856 | 4 | 1.53172 / 48.84 |  |
| 12 | sphere | -210.721 | 7.15 | air |  |
| 13 | sphere | infinity | 0 | air | stop |
| 14 | sphere | 20.622 | 3.2 | 1.84666 / 23.78 |  |
| 15 | sphere | 246.161 | 3.515 | air |  |
| 16 | even asphere | -266.178 | 1.2 | 1.80610 / 40.88 |  |
| 17 | even asphere | 20.008 | d17 | air |  |
| 18 | sphere | -590.282 | 6 | 1.63980 / 34.47 |  |
| 19 | sphere | -41.561 | d19 | air |  |
| 20 | sphere | 59.92 | 7 | 1.57501 / 41.50 |  |
| 21 | sphere | -609.935 | 6.012 | air |  |
| 22 | sphere | -47.461 | 2 | 1.84666 / 23.78 |  |
| 23 | sphere | -259.213 | d23 | air |  |
| 24 | even asphere | -45.688 | 2.8 | 1.53116 / 56.04 |  |
| 25 | even asphere | 50.945 | d25 | air |  |
| 26 | even asphere | -59.444 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 16 | -1 | -9E-05 | 0 | 0 | 0 | 0 | 0 |
| 17 | -0.9033 | -1.517E-05 | 3.5669E-08 | -2.308E-10 | 0 | 0 | 0 |
| 24 | -14.5312 | -5.779E-06 | 2.6773E-08 | -3.5126E-11 | 2.1847E-14 | -6.3646E-18 | 0 |
| 25 | 0 | -2.5184E-05 | 3.8089E-08 | -5.7101E-11 | 6.062E-14 | -3.8361E-17 | 1.0085E-20 |
| 26 | -0.9377 | 3.6543E-08 | 4.4815E-11 | -4.9371E-14 | 1.6311E-17 | -2.6339E-21 | 1.6296E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.7 | mm | 0.0148 | printed | Table 4 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 6 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 6 |
| m_3 | magnification, absolute value | position 3 | 168 |  | 2.7 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 72.9 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.6 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
