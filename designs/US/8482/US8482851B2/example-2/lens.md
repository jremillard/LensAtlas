# Projection system with a curved mirror, 15 lenses, f/1.8

- lens: US8482851B2/example-2
- source: US8482851B2
- example: Example 2, in text.md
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

- Object at a distance of -0.0579 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d24 | d26 | d28 | d29 |
|---|---|---|---|---|---|
| 1 | 1.13 | 4.65 | 1.05 | 230.22 | -412.38 |
| 2 | 1.76 | 4.02 | 2.35 | 228.92 | -450 |
| 3 | 3.09 | 2.69 | 4.56 | 226.71 | -563.7 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.5 | air |  |
| 3 | sphere | 32.45 | 10.32 | 1.497 / 81.5 |  |
| 4 | sphere | -58.82 | 0.39 | air |  |
| 5 | sphere | 23.55 | 10.17 | 1.497 / 81.5 |  |
| 6 | sphere | -39.6 | 1.2 | 1.834 / 37.2 |  |
| 7 | sphere | 154.26 | 4.64 | air |  |
| 8 | sphere | 116.98 | 1.2 | 1.8052 / 25.4 |  |
| 9 | sphere | 15.81 | 7.21 | 1.4875 / 70.2 |  |
| 10 | sphere | -36.8 | 2.66 | air |  |
| 11 | sphere | -18.56 | 1.2 | 1.7015 / 41.2 |  |
| 12 | sphere | 35.03 | 5.31 | 1.8467 / 23.8 |  |
| 13 | sphere | -26.92 | 1.2 | air |  |
| 14 | sphere | infinity | 1.27 | air | stop |
| 15 | sphere | 34 | 5.54 | 1.5174 / 52.4 |  |
| 16 | sphere | -23.85 | 1.2 | 1.8061 / 33.3 |  |
| 17 | sphere | 430.52 | d17 | air |  |
| 18 | sphere | 25.62 | 6.63 | 1.7725 / 49.6 |  |
| 19 | sphere | -116.57 | 0.15 | 1.5277 / 41.8 |  |
| 20 | even asphere | -95.5 | 6.18 | air |  |
| 21 | sphere | -36.58 | 4 | 1.834 / 37.2 |  |
| 22 | sphere | 22.08 | 5.58 | air |  |
| 23 | sphere | -25.25 | 1.19 | 1.7725 / 49.6 |  |
| 24 | sphere | -39.52 | d24 | air |  |
| 25 | sphere | -36.77 | 4.92 | 1.6034 / 38.0 |  |
| 26 | sphere | -23.23 | d26 | air |  |
| 27 | even asphere | 20.92 | 5.5 | 1.491 / 57.6 |  |
| 28 | even asphere | 17.95 | d28 | air |  |
| 29 | even asphere | -71.17 | d29 | mirror |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 2.604 | 0 | 4.164E-07 | 0 | -3.552E-09 | 0 | -2.048E-11 | 0 | 9.077E-14 | 0 | 0 | 0 | 0 |
| 27 | -2.738 | -3.574E-06 | 1.759E-05 | -7.14E-07 | -2.158E-08 | 2.674E-10 | 5.321E-11 | -4.754E-13 | -5.667E-14 | 9.84E-16 | 2.547E-17 | -5.754E-19 | -2.219E-21 |
| 28 | -1.697 | 8.828E-05 | -1.41E-05 | 9.949E-07 | -5.516E-08 | -4.427E-10 | 9.079E-11 | 5.099E-13 | -1.034E-13 | -2.934E-16 | 6.735E-17 | 2.054E-19 | -2.316E-20 |
| 29 | -2.511 | -3.57E-06 | -2.153E-07 | 4.707E-10 | 1.549E-11 | -2.62E-14 | -1.337E-15 | 8.258E-19 | 7.424E-20 | 2.279E-23 | -2.334E-24 | -4.925E-27 | 5.268E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 9.89 |  | 0.4945 | printed | Table 19, conditional expression (3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditional values prints this value for the corner of the display that is farthest
  from the axis, but not the height of the corner. 11 mm is an estimate; between 10 and 12 mm the
  value changes by about 5 % at most.
- The F-number is that on the side of the display, so the numerical aperture there is 1/(2 F).
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- The patent does not print where the display lies. Its distance was calculated from the paraxial
  image on the screen at the middle distance, and it fits the other distances too.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
