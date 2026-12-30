# Projection system with three curved mirrors, 8 lenses, f/2.3

- lens: US11079579B2/example-3
- source: US11079579B2
- example: Example 3, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.53
- f_number: 2.3
- numerical_aperture: 0.2174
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
- Numerical aperture at the object 0.2174.
- Fields, object height in mm as (x, y): (0, 3.3), (0, 6.7), (0, 10).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 40 | 1.516 / 64.14 | plane plate |
| 2 | sphere | infinity | 0.95 | air |  |
| 3 | sphere | 61.06 | 3.1 | 1.713 / 53.87 |  |
| 4 | sphere | -129.4 | 11.97 | air |  |
| 5 | sphere | 38.17 | 3.5 | 1.606 / 43.70 |  |
| 6 | sphere | 52.89 | 7.52 | air |  |
| 7 | sphere | 42.53 | 6.27 | 1.595 / 67.74 |  |
| 8 | sphere | -33.38 | 1.49 | 1.883 / 40.76 |  |
| 9 | sphere | 37.82 | 5.57 | air |  |
| 10 | sphere | infinity | 7.12 | air | stop |
| 11 | sphere | 154.34 | 4.36 | 1.497 / 81.54 |  |
| 12 | sphere | -49.4 | 7.1 | air |  |
| 13 | even asphere | 82.03 | 7.41 | 1.595 / 67.74 |  |
| 14 | even asphere | -40.78 | 5.23 | air |  |
| 15 | sphere | -25.18 | 3.11 | 1.883 / 40.76 |  |
| 16 | sphere | -55.6 | 11.24 | air |  |
| 17 | even asphere | -51.32 | 4.75 | 1.654 / 39.70 |  |
| 18 | even asphere | -33.57 | 204.98 | air |  |
| 19 | even asphere | -86.27 | -115.47 | mirror |  |
| 20 | sphere | 242.44 | 109.86 | mirror |  |
| 21 | sphere | 300.61 | -886.9 | mirror |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 14.68 | 1.616E-06 | 8.492E-10 |
| 14 | -0.3806 | 1.692E-07 | -1.487E-09 |
| 17 | 1.494 | 3.147E-07 | -4.813E-09 |
| 18 | -0.1119 | -4.463E-08 | -2.543E-09 |
| 19 | -1.044 | 3.448E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.53 | mm | 0.0461 | printed | Tables 7 to 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the system from the screen to the display. It is turned round here, from the
  display to the screen, like the other mirror systems.
- The patent does not print the distance of the screen. The last distance here is the one with the
  sharpest picture over the whole field, found by tracing; the magnification is then about 85 times.
  The printed value is 1/0.013 = 77.
- L = 10 in the table is taken as the distance from the axis to the farthest point of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
