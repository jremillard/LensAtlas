# Projection system with three curved mirrors, 8 lenses, f/8

- lens: US11079579B2/example-5
- source: US11079579B2
- example: Example 5, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.85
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

- Object at a distance of 36.835 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 10.0), (0, 20.0), (0, 29.9).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 377.81 | 6 | 1.762 / 40.10 |  |
| 2 | sphere | -90.56 | 23.82 | air |  |
| 3 | sphere | 36.5 | 6 | 1.497 / 81.54 |  |
| 4 | sphere | -27.76 | 2.25 | 1.834 / 37.16 |  |
| 5 | sphere | 63.19 | 8.64 | air |  |
| 6 | sphere | infinity | 5 | air | stop |
| 7 | sphere | 149.81 | 2.9 | 1.593 / 35.31 |  |
| 8 | sphere | -34.36 | 3.55 | air |  |
| 9 | sphere | 50.89 | 3 | 1.834 / 37.16 |  |
| 10 | sphere | 27.21 | 6.01 | 1.497 / 81.54 |  |
| 11 | sphere | -89.56 | 7.32 | air |  |
| 12 | sphere | -34.32 | 2 | 1.728 / 28.46 |  |
| 13 | sphere | -55.55 | 17.43 | air |  |
| 14 | sphere | -25.36 | 2.96 | 1.728 / 28.46 |  |
| 15 | sphere | -25.4 | 139.97 | air |  |
| 16 | even asphere | -92.71 | -102.08 | mirror |  |
| 17 | sphere | 473.05 | 72.26 | mirror |  |
| 18 | even asphere | 378.03 | -350.7 | mirror |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 16 | -1.007 | 3.622E-08 |
| 18 | -21.17 | 9.184E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.85 | mm | 0.0754 | printed | Tables 13 to 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the system from the screen to the display. It is turned round here, from the
  display to the screen, like the other mirror systems.
- The patent does not print the distance of the screen. The last distance here is the one with the
  sharpest picture over the whole field, found by tracing; the magnification is then about 22 times.
  The printed value is 1/0.043 = 23.
- L = 29.9 in the table is taken as the distance from the axis to the farthest point of the display.
- The distance from the last lens to the display is not printed. 36.835 mm gives the printed
  magnification.
- The light at the display is not parallel to the axis: the chief rays point to the image of the
  stop, about 105 mm in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
