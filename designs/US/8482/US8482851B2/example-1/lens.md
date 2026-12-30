# Projection system with a curved mirror, 15 lenses, f/1.8

- lens: US8482851B2/example-1
- source: US8482851B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: 1.8
- half_field_deg: not given
- numerical_aperture: 0.2778
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Fujifilm, from the patent "Projection
optical system and projection display device using the same". 15 lenses make a real image of the
display. A curved aspheric mirror behind them enlarges it on the screen. All surfaces share one
axis, and the display lies beside it. The table runs from the display to the screen. It gives 3
distances of the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d21 | d27 | d29 | d31 | d32 |
|---|---|---|---|---|---|
| 1 | 0.87 | 4.79 | 0.89 | 222.22 | -407.91 |
| 2 | 1.49 | 4.17 | 2.11 | 221 | -445 |
| 3 | 2.84 | 2.82 | 4.8 | 218.31 | -556.91 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.75 | air |  |
| 3 | sphere | 24.74 | 12.32 | 1.497 / 81.5 |  |
| 4 | sphere | -222.15 | 0.3 | air |  |
| 5 | sphere | 27.7 | 10.94 | 1.4875 / 70.2 |  |
| 6 | sphere | -33.06 | 1.4 | 1.7552 / 27.5 |  |
| 7 | sphere | 192.49 | 0.5 | air |  |
| 8 | even asphere | 62.57 | 3 | 1.5101 / 56.2 |  |
| 9 | even asphere | 71.52 | 1.13 | air |  |
| 10 | sphere | 154.92 | 1.2 | 1.8061 / 33.3 |  |
| 11 | sphere | 17.06 | 7.83 | 1.5638 / 60.7 |  |
| 12 | sphere | -29.41 | 1.54 | air |  |
| 13 | sphere | -17.55 | 1.2 | 1.804 / 46.6 |  |
| 14 | sphere | -6989.33 | 0.5 | air |  |
| 15 | sphere | 212.68 | 4.21 | 1.8467 / 23.8 |  |
| 16 | sphere | -25.52 | 3.25 | air |  |
| 17 | sphere | infinity | 3.62 | air | stop |
| 18 | sphere | 24.63 | 6.22 | 1.4875 / 70.2 |  |
| 19 | sphere | -26.45 | 0.2 | air |  |
| 20 | sphere | -26.17 | 1.2 | 1.8061 / 33.3 |  |
| 21 | sphere | 102.23 | d21 | air |  |
| 22 | sphere | 25.36 | 4.87 | 1.7725 / 49.6 |  |
| 23 | sphere | -187.36 | 5.9 | air |  |
| 24 | sphere | -62.23 | 1.2 | 1.6385 / 55.4 |  |
| 25 | sphere | 17.12 | 6.11 | air |  |
| 26 | sphere | -29.54 | 1.2 | 1.6968 / 55.5 |  |
| 27 | sphere | -82.69 | d27 | air |  |
| 28 | sphere | -44.41 | 4.65 | 1.6034 / 38.0 |  |
| 29 | sphere | -24.64 | d29 | air |  |
| 30 | even asphere | 19.73 | 5.5 | 1.491 / 57.6 |  |
| 31 | even asphere | 16.88 | d31 | air |  |
| 32 | even asphere | -63.44 | d32 | mirror |  |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | -15.457 | 0 | 1.162E-05 | 0 | -2.139E-07 | 0 | 1.064E-10 | 0 | 8.675E-13 | 0 | 0 | 0 | 0 |
| 9 | -23.583 | 0 | 2.006E-05 | 0 | -2.279E-07 | 0 | 2.068E-10 | 0 | 1.456E-12 | 0 | 0 | 0 | 0 |
| 30 | -2.011 | 1.466E-06 | -1.523E-07 | 2.553E-08 | -3.13E-08 | -1.642E-11 | 6.044E-11 | -6.594E-14 | -5.452E-14 | 3.741E-16 | 1.849E-17 | -4.822E-21 | -3.74E-21 |
| 31 | -2.476 | 4.229E-05 | 1.221E-05 | -2.587E-07 | -5.163E-08 | 2.117E-11 | 9.983E-11 | 4.635E-13 | -1.057E-13 | -3.806E-16 | 5.386E-17 | -2.598E-19 | 5.156E-21 |
| 32 | -1.99 | 2.198E-06 | -1.576E-07 | -3.837E-10 | 1.208E-11 | 6.453E-16 | -1.02E-15 | 8.978E-19 | 6.225E-20 | -3.403E-23 | -2.436E-24 | -2.003E-27 | 5.51E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 9.85 |  | 0.4925 | printed | Table 19, conditional expression (3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditional values prints this value for the corner of the display that is farthest
  from the axis, but not the height of the corner. 11 mm is an estimate; between 10 and 12 mm the
  value changes by about 5 % at most.
- The F-number is that on the side of the display, so the numerical aperture there is 1/(2 F).
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- The patent does not print where the display lies. It was put at surface 1, the front of the glass
  block: there the paraxial image falls on the screen at every printed distance.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
