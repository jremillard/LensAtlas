# Projection system with three curved mirrors, 8 lenses, f/2.8

- lens: US11079579B2/example-7
- source: US11079579B2
- example: Example 7, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.57
- f_number: 2.8
- numerical_aperture: 0.1786
- wavelength_um: 0.5876
- reading: AI

## Description

A system by Canon that can be used as a projector lens or, the other way round, as a camera lens,
from the patent "Image forming optical system, and imaging apparatus and projecting apparatus having
the same". 8 lenses make a real image of the display. Three curved mirrors behind them enlarge it on
a screen that is very close. All faces share one axis; only one half of the field is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.1786.
- Fields, object height in mm as (x, y): (0, 3.3), (0, 6.7), (0, 10).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 40 | 1.516 / 64.14 | plane plate |
| 2 | sphere | infinity | 3.96 | air |  |
| 3 | sphere | 62.8 | 4 | 1.713 / 53.87 |  |
| 4 | sphere | -170.5 | -0.01 | air |  |
| 5 | sphere | 51.65 | 4.14 | 1.606 / 43.70 |  |
| 6 | sphere | 120.31 | 15.07 | air |  |
| 7 | sphere | 36.76 | 6 | 1.595 / 67.74 |  |
| 8 | sphere | -34.5 | 1.38 | 1.883 / 40.76 |  |
| 9 | sphere | 43.67 | 5.83 | air |  |
| 10 | sphere | infinity | 2.82 | air | stop |
| 11 | sphere | -451.42 | 5 | 1.497 / 81.54 |  |
| 12 | sphere | -44.49 | 14.67 | air |  |
| 13 | even asphere | 104.08 | 10.46 | 1.595 / 67.74 |  |
| 14 | even asphere | -33.99 | 2.31 | air |  |
| 15 | sphere | -25.21 | 2 | 1.883 / 40.76 |  |
| 16 | sphere | -74.55 | 14.21 | air |  |
| 17 | even asphere | -50.86 | 5.57 | 1.883 / 40.76 |  |
| 18 | even asphere | -34.24 | 218.7 | air |  |
| 19 | even asphere | -83.28 | -125.8 | mirror |  |
| 20 | sphere | 221.56 | 109.97 | mirror |  |
| 21 | even asphere | 189.72 | -807.6 | mirror |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | 3.044E-06 | -4.303E-10 | 1.18E-11 | 0 | 0 |
| 14 | -0.344 | 6.327E-07 | -6.008E-09 | -4.187E-12 | 0 | 0 |
| 17 | -0.9733 | 3.037E-07 | -3.296E-09 | 0 | 0 | 0 |
| 18 | 0 | 1.068E-06 | -9.028E-10 | 0 | 0 | 0 |
| 19 | -0.8852 | 3.962E-07 | 0 | 0 | 1.34E-17 | -4.737E-21 |
| 21 | -1.813 | -1.084E-08 | 1.19E-12 | 1.026E-16 | 9.909E-21 | -4.067E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.57 | mm | 0.0343 | printed | Tables 19 to 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the system from the screen to the display. It is turned round here, from the
  display to the screen, like the other mirror systems.
- The patent does not print the distance of the screen. The last distance here is the one with the
  sharpest picture over the whole field, found by tracing; the magnification is then about 103
  times. The printed value is 1/0.013 = 77.
- L = 10 in the table is taken as the distance from the axis to the farthest point of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
