# Projection system with a curved mirror, 10 lenses

- lens: US10107996B2/embodiment-1
- source: US10107996B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Delta Electronics, from the patent
"Wide-angle projection optical system". 9 lenses make a real image of the display. A lens with a
mirrored back enlarges it on the screen, about 146 times. 7 surfaces are aspheric. All surfaces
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
- Stop: surface 10.
- F-number: not given in the text. No expected value depends on it. Use F/2.4 at the display for
  drawings.
- Fields, object height in mm as (x, y): (0, 3.7), (0, 7.4), (0, 11).
- Image: the screen, at the last thickness behind the mirror.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.05 | 1.51 / 63.0 | plane plate |
| 2 | sphere | infinity | 19.936 | air |  |
| 3 | sphere | -1421.486 | 2.614 | 1.497 / 81.5 |  |
| 4 | sphere | -29.764 | 0.15 | air |  |
| 5 | sphere | 410.168 | 2.306 | 1.603 / 65.4 |  |
| 6 | sphere | -47.968 | 2.954 | air |  |
| 7 | sphere | -20.458 | 1 | 1.6668 / 33.0 |  |
| 8 | sphere | 21.148 | 3.286 | 1.497 / 81.5 |  |
| 9 | sphere | -29.89 | 0.96 | air |  |
| 10 | sphere | infinity | 0.361 | air | stop |
| 11 | sphere | 42.326 | 2.935 | 1.66672 / 48.3 |  |
| 12 | sphere | -31.694 | 23.32 | air |  |
| 13 | even asphere | 72.172 | 6.589 | 1.5254 / 56.0 |  |
| 14 | even asphere | -1692.62 | 1.439 | air |  |
| 15 | sphere | 56.672 | 5.066 | 1.65412 / 39.7 |  |
| 16 | sphere | -138.685 | 3.492 | air |  |
| 17 | sphere | -33.126 | 6.706 | 1.603 / 65.4 |  |
| 18 | sphere | 196.555 | 1.561 | air |  |
| 19 | even asphere | -89.079 | 4.505 | 1.5254 / 56 |  |
| 20 | even asphere | 32.955 | 103.683 | air |  |
| 21 | even asphere | -86.71 | 6.923 | 1.5254 / 56 |  |
| 22 | even asphere | -62.982 | -6.923 | mirror |  |
| 23 | even asphere | -86.71 | -613.116 | air |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -8.826 | -1.334E-05 | -2.443E-08 | -5.594E-11 | -3.515E-13 | 3.856E-16 |
| 14 | -309000 | 4.526E-06 | 2.188E-08 | -7.79E-11 | 1.208E-14 | 1.016E-15 |
| 19 | -50.607 | 8.271E-06 | 9.983E-09 | 3.272E-11 | -6.168E-14 | 1.723E-17 |
| 20 | -4.391 | -3.152E-06 | 2.616E-09 | 2.269E-12 | 8.648E-15 | 5.275E-18 |
| 21 | -1.877 | -8.721E-07 | 2.383E-11 | 9.764E-15 | -1.02E-18 | 2.334E-23 |
| 22 | -2.965 | -8.61E-07 | 5.423E-11 | -5.071E-16 | -3.133E-19 | 5.454E-24 |
| 23 | -1.877 | -8.721E-07 | 2.383E-11 | 9.764E-15 | -1.02E-18 | 2.334E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| object_distance | paraxial distance of the display from surface 1 that belongs to the printed screen distance |  | 0.7 | mm | 0.08 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints most refractive indices with two decimals only. The Abbe numbers name the
  glasses, so their five-digit indices are used here. 1.53 / 56.0 is written as 1.5254, a
  cycloolefin plastic.
- Two numbers of Table 2 are misprints. K of surface 14 is printed as 3.09e+05; with a plus sign the
  surface ends 3 mm from the axis, so a minus sign is lost: with -3.09e+05 the lens is sharp. A10 of
  surface 19 is printed as -6.168e-13; with -6.168e-14 the picture is sharp from the middle to 11 mm
  (blur below 2 mm on a screen 146 times as large), with the printed number the edge is blurred by
  11 to 70 mm. The example of Table 3 has a term of the same size there.
- The curved mirror is the back of a lens: the light passes its front surface twice. The table lists
  the display side first, and so does this file.
- The patent gives no F-number and no size of the display. The fields end at the height up to which
  the picture is sharp.
- The screen lies far behind the last surface, so the display distance that belongs to it is the
  best check of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
