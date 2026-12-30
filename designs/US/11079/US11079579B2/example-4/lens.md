# Projection system with three curved mirrors, 7 lenses, f/10

- lens: US11079579B2/example-4
- source: US11079579B2
- example: Example 4, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.86
- f_number: 10
- numerical_aperture: 0.05
- wavelength_um: 0.5876
- reading: AI

## Description

A system by Canon that can be used as a projector lens or, the other way round, as a camera lens,
from the patent "Image forming optical system, and imaging apparatus and projecting apparatus having
the same". 7 lenses make a real image of the display. Three curved mirrors behind them enlarge it on
a screen that is very close. All faces share one axis; only one half of the field is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 37.19 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.05.
- Fields, object height in mm as (x, y): (0, 8.7), (0, 17.4), (0, 26).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 105.62 | 6.38 | 1.606 / 43.70 |  |
| 2 | sphere | -93 | 7.5 | air |  |
| 3 | sphere | 48.16 | 3.12 | 1.806 / 40.92 |  |
| 4 | sphere | 28.44 | 4.59 | air |  |
| 5 | sphere | 27.44 | 7.23 | 1.497 / 81.54 |  |
| 6 | sphere | -26.76 | 1.5 | 1.883 / 40.76 |  |
| 7 | sphere | 817.14 | 12.69 | air |  |
| 8 | sphere | infinity | 6.33 | air | stop |
| 9 | sphere | -153.86 | 4.01 | 1.658 / 50.88 |  |
| 10 | sphere | -40.38 | 1.61 | air |  |
| 11 | sphere | 68.81 | 7 | 1.595 / 67.74 |  |
| 12 | sphere | -44.47 | 6 | air |  |
| 13 | sphere | -33.38 | 2.5 | 1.806 / 40.92 |  |
| 14 | sphere | -137.88 | 199.42 | air |  |
| 15 | even asphere | -106.16 | -167.3 | mirror |  |
| 16 | sphere | 299.71 | 122.01 | mirror |  |
| 17 | sphere | 336.66 | -364.2 | mirror |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.9239 | 4.588E-08 | 6.78E-12 | -1.28E-16 | -1.31E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.86 | mm | 0.0714 | printed | Tables 10 to 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the system from the screen to the display. It is turned round here, from the
  display to the screen, like the other mirror systems.
- The patent does not print the distance of the screen. The last distance here is the one with the
  sharpest picture over the whole field, found by tracing; the magnification is then about 27 times.
  The printed value is 1/0.038 = 26.
- L = 26 in the table is taken as the distance from the axis to the farthest point of the display.
- The light at the display is not parallel to the axis: the chief rays point to the image of the
  stop, about 95 mm in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
