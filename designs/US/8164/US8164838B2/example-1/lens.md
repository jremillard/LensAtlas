# Projection system with a curved mirror, 11 lenses

- lens: US8164838B2/example-1
- source: US8164838B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection optical system and projection type image display device". 11 lenses make a real image of
the display. A curved aspheric mirror behind them enlarges it on the screen. All surfaces share one
axis, and the display lies beside it. The table runs from the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 6 | air |  |
| 3 | sphere | infinity | 7 | 1.53172 / 48.84 |  |
| 4 | sphere | -32.444 | 0.2 | air |  |
| 5 | sphere | 30.025 | 8 | 1.497 / 81.54 |  |
| 6 | sphere | -68.297 | 0.1 | air |  |
| 7 | sphere | 21.238 | 4.5 | 1.48749 / 70.44 |  |
| 8 | sphere | 69.618 | 4.715 | air |  |
| 9 | sphere | -29.423 | 1.2 | 1.84666 / 23.78 |  |
| 10 | sphere | 20.727 | 10.39 | air |  |
| 11 | sphere | infinity | 3 | air | stop |
| 12 | even asphere | 49.79 | 5.2 | 1.54814 / 45.82 |  |
| 13 | even asphere | -17.122 | 1.269 | air |  |
| 14 | sphere | -41.162 | 1.4 | 1.80611 / 40.73 |  |
| 15 | sphere | -75.319 | 40.718 | air |  |
| 16 | sphere | 37.349 | 7 | 1.67003 / 47.20 |  |
| 17 | sphere | -851.389 | 7.985 | air |  |
| 18 | sphere | -24.367 | 1.8 | 1.80518 / 25.46 |  |
| 19 | sphere | -49.195 | 4.561 | air |  |
| 20 | even asphere | -23.107 | 2 | 1.53116 / 56.05 |  |
| 21 | even asphere | 125.422 | 20.213 | air |  |
| 22 | sphere | -126.03 | 4 | 1.5168 / 64.20 |  |
| 23 | sphere | -91.621 | 50 | air |  |
| 24 | even asphere | -54.765 | -50 | mirror |  |
| 25 | sphere | -91.621 | -4 | 1.5168 / 64.20 |  |
| 26 | sphere | -126.03 | 4 | mirror |  |
| 27 | sphere | -91.621 | 700 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -6.53174E-06 | -1.43929E-08 | 3.91225E-11 | 0 | 0 |
| 13 | -0.714101 | -6.83594E-08 | -1.67489E-08 | 0 | 0 | 0 |
| 20 | -1 | 4.70249E-05 | -1.26636E-07 | 2.36198E-10 | -2.19681E-13 | 8.69392E-17 |
| 21 | -1 | -2.58294E-05 | -1.27087E-08 | 2.78096E-11 | 0 | 0 |
| 24 | -0.505675 | 1.72731E-07 | -2.4204E-10 | 2.6525E-13 | -1.93582E-16 | 5.13394E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| r1 | focal length of the whole system over that of the lenses alone (surfaces 1 to 23), without sign |  | 0.312 |  | 0.004 | printed | Table 2 |
| r2 | focal length of the first lens group (surfaces 1 to 15) over that of the second (surfaces 16 to 23), without sign |  | 0.517 |  | 0.005 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the conic constant of the first mirror is printed as -5.05675E-00,
  -5.05675E-01 is meant. Only then is the picture sharp.
- Misprint corrected: the index of the last lens, through which the light passes twice, is printed
  as 1.15680 for the way back, 1.51680 is meant.
- The second mirror is the silvered rear side of the last lens, which the light crosses twice.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
