# Projection system with a curved mirror, 12 lenses

- lens: US10107996B2/embodiment-2
- source: US10107996B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Delta Electronics, from the patent
"Wide-angle projection optical system". 11 lenses make a real image of the display. A lens with a
mirrored back enlarges it on the screen, about 147 times. 7 surfaces are aspheric. All surfaces
share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.7 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.4 at the display for
  drawings.
- Fields, object height in mm as (x, y): (0, 3.7), (0, 7.4), (0, 11).
- Image: the screen, at the last thickness behind the mirror.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.05 | 1.51 / 63.0 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | infinity | 18 | 1.51633 / 64.1 | plane plate |
| 4 | sphere | infinity | 5 | air |  |
| 5 | sphere | 48.9351 | 5.448 | 1.497 / 81.5 |  |
| 6 | sphere | -69.6432 | 0.128 | air |  |
| 7 | sphere | 350.5973 | 3.62 | 1.48749 / 70.2 |  |
| 8 | sphere | -60.8138 | 0.15 | air |  |
| 9 | sphere | 53.6141 | 4.219 | 1.497 / 81.5 |  |
| 10 | sphere | -91.3327 | 1.86 | air |  |
| 11 | sphere | 85.8327 | 11.213 | 1.7495 / 35.3 |  |
| 12 | sphere | 75.3116 | 3.026 | air |  |
| 13 | sphere | -20.8099 | 2.834 | 1.68893 / 31.1 |  |
| 14 | sphere | 18.2072 | 4.347 | 1.497 / 81.5 |  |
| 15 | sphere | -33.3142 | 1.848 | air |  |
| 16 | sphere | 36.1211 | 11.073 | 1.59551 / 39.2 |  |
| 17 | sphere | -37.1867 | 20.315 | air |  |
| 18 | even asphere | 49.3392 | 5.21 | 1.5254 / 56.0 |  |
| 19 | even asphere | -5321.1473 | 0.196 | air |  |
| 20 | sphere | 69.0805 | 5.819 | 1.7552 / 27.5 |  |
| 21 | sphere | -337.8203 | 3.626 | air |  |
| 22 | sphere | -32.3685 | 11 | 1.62041 / 60.3 |  |
| 23 | sphere | 743.4352 | 1.637 | air |  |
| 24 | even asphere | -43.9674 | 5.485 | 1.5254 / 56.0 |  |
| 25 | even asphere | 34.7057 | 102.68 | air |  |
| 26 | even asphere | -82.1935 | 6.244 | 1.5254 / 56.0 |  |
| 27 | even asphere | -62.4958 | -6.244 | mirror |  |
| 28 | even asphere | -82.1935 | -625.847 | air |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0.0352 | -7.1386E-06 | -8.138E-09 | -5.3639E-11 | -3.4127E-13 | -5.6496E-16 |
| 19 | -932.1597 | 1.2229E-06 | 5.0426E-09 | -7.9514E-11 | -3.0201E-13 | 2.9009E-16 |
| 24 | -11.1474 | 1.0568E-05 | 1.6169E-08 | 3.9028E-11 | -8.8211E-14 | 1.9858E-17 |
| 25 | -4.7449 | -2.033E-06 | 6.3947E-09 | 5.6832E-12 | 4.6915E-15 | 1.0894E-17 |
| 26 | -1.9369 | -8.7074E-07 | 2.3081E-11 | 9.7287E-15 | -1.0514E-18 | 2.0919E-23 |
| 27 | -2.8101 | -8.5863E-07 | 5.332E-11 | -7.9959E-16 | -3.2209E-19 | 5.7242E-24 |
| 28 | -1.9369 | -8.7074E-07 | 2.3081E-11 | 9.7287E-15 | -1.0514E-18 | 2.0919E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| object_distance | paraxial distance of the display from surface 1 that belongs to the printed screen distance |  | 0.7 | mm | 0.08 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints most refractive indices with two decimals only. The Abbe numbers name the
  glasses, so their five-digit indices are used here. 1.53 / 56.0 is written as 1.5254, a
  cycloolefin plastic.
- Two misprints of Table 4 are corrected. Surfaces 26 and 28 are the same surface, passed twice. The
  line of surface 28 repeats the terms A4 to A12 of surface 27, so those of surface 26 are used. A10
  of surface 26 is printed as +1.0514e-18; it must be negative, as in the example of Table 2
  (-1.020e-18). With both corrections the picture is sharp from the middle to 11 mm (blur below 1.3
  mm on a screen 147 times as large); as printed it is blurred by 17 to 360 mm at 8 to 11 mm.
- The curved mirror is the back of a lens: the light passes its front surface twice. The table lists
  the display side first, and so does this file.
- The patent gives no F-number and no size of the display. The fields end at the height up to which
  the picture is sharp.
- The screen lies far behind the last surface, so the display distance that belongs to it is the
  best check of the table.
- Stop: the text places it inside the first lens group, on its image side, without a surface number.
- The table was read by an AI from the text of the patent and traced before it was taken.
