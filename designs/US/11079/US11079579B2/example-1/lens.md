# Projection system with three curved mirrors, 8 lenses, f/8

- lens: US11079579B2/example-1
- source: US11079579B2
- example: Example 1, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.14
- f_number: 8
- numerical_aperture: 0.0625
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

- Object at a distance of 38.19 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 9.7), (0, 19.4), (0, 29).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 107.15 | 6.9 | 1.606 / 43.70 |  |
| 2 | sphere | -110.73 | 21.91 | air |  |
| 3 | sphere | 25.28 | 7.06 | 1.487 / 70.23 |  |
| 4 | sphere | -26.03 | 1.62 | 1.883 / 40.76 |  |
| 5 | sphere | 44.93 | 5.55 | air |  |
| 6 | sphere | infinity | 5.17 | air | stop |
| 7 | sphere | 3895.3 | 4.45 | 1.658 / 50.88 |  |
| 8 | sphere | -29.83 | 1.94 | air |  |
| 9 | sphere | 80.18 | 2 | 1.729 / 54.68 |  |
| 10 | sphere | 29.05 | 8 | 1.595 / 67.74 |  |
| 11 | sphere | -50.21 | 6 | air |  |
| 12 | sphere | -31.53 | 2.54 | 1.806 / 40.92 |  |
| 13 | sphere | -119.24 | 14.7 | air |  |
| 14 | sphere | -33.57 | 6.76 | 1.613 / 44.30 |  |
| 15 | sphere | -29.24 | 172.8 | air |  |
| 16 | even asphere | -107.3 | -146.53 | mirror |  |
| 17 | sphere | 306.07 | 117.03 | mirror |  |
| 18 | sphere | 395.56 | -432.4 | mirror |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.9533 | 5.644E-08 | 3.912E-12 | 1.879E-16 | -3.003E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.14 | mm | 0.0846 | printed | Tables 1 to 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the system from the screen to the display. It is turned round here, from the
  display to the screen, like the other mirror systems.
- The patent does not print the distance of the screen. The last distance here is the one with the
  sharpest picture over the whole field, found by tracing; the magnification is then about 26 times.
  The printed value is 1/0.044 = 23.
- L = 29 in the table is taken as the distance from the axis to the farthest point of the display.
- The light at the display is not parallel to the axis: the chief rays point to the image of the
  stop, about 102 mm in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
