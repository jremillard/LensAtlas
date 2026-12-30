# Projection system with three curved mirrors, 7 lenses, f/10

- lens: US11079579B2/example-6
- source: US11079579B2
- example: Example 6, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.81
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

- Object at a distance of 38.3 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.05.
- Fields, object height in mm as (x, y): (0, 9.2), (0, 18.4), (0, 27.5).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 50.03 | 5.15 | 1.583 / 59.38 |  |
| 2 | sphere | 357.37 | 11.64 | air |  |
| 3 | sphere | 26.03 | 8 | 1.595 / 67.74 |  |
| 4 | sphere | 612.87 | 2.5 | 1.728 / 28.46 |  |
| 5 | sphere | 53.94 | 3.05 | air |  |
| 6 | sphere | infinity | 3.35 | air | stop |
| 7 | sphere | 61.17 | 2 | 1.72 / 41.98 |  |
| 8 | sphere | 16.25 | 10 | 1.595 / 67.74 |  |
| 9 | sphere | -29.03 | 4 | air |  |
| 10 | sphere | -14.6 | 2 | 1.772 / 49.60 |  |
| 11 | sphere | -23.22 | 8.26 | air |  |
| 12 | sphere | -55.29 | 6.43 | 1.569 / 56.36 |  |
| 13 | sphere | -23.71 | 85.81 | air |  |
| 14 | even asphere | -68.63 | -74.45 | mirror |  |
| 15 | sphere | 208.85 | 43.18 | mirror |  |
| 16 | even asphere | 154.66 | -354.2 | mirror |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.5897 | 2.728E-07 | 7.19E-11 | -1.618E-14 | 1.765E-18 |
| 16 | -5.793 | -1.411E-07 | 3.076E-11 | -2.764E-15 | 1.107E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.81 | mm | 0.0712 | printed | Tables 16 to 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the system from the screen to the display. It is turned round here, from the
  display to the screen, like the other mirror systems.
- The patent does not print the distance of the screen. The last distance here is the one with the
  sharpest picture over the whole field, found by tracing; the magnification is then about 22 times.
  The printed value is 1/0.044 = 23.
- L = 27.5 in the table is taken as the distance from the axis to the farthest point of the display.
- The distance from the last lens to the display is not printed. 38.3 mm gives the printed
  magnification.
- The light at the display is not parallel to the axis: the chief rays point to the image of the
  stop, about 76 mm in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
