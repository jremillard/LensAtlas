# Projection system with a curved mirror, 15 lenses, f/1.8

- lens: US8482851B2/example-3
- source: US8482851B2
- example: Example 3, in text.md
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

- Object at a distance of -0.0348 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d24 | d26 | d28 | d29 |
|---|---|---|---|---|---|
| 1 | 1.08 | 4.87 | 1.15 | 217.8 | -411.5 |
| 2 | 1.72 | 4.23 | 2.65 | 216.3 | -450 |
| 3 | 3.54 | 2.41 | 5.84 | 213.11 | -566.03 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.5 | air |  |
| 3 | sphere | 35.43 | 10.28 | 1.497 / 81.5 |  |
| 4 | sphere | -51.31 | 0.4 | air |  |
| 5 | sphere | 26.18 | 10.06 | 1.497 / 81.5 |  |
| 6 | sphere | -35.33 | 1.2 | 1.8061 / 33.3 |  |
| 7 | sphere | 145.96 | 6.78 | air |  |
| 8 | sphere | 72.08 | 1.2 | 1.8052 / 25.4 |  |
| 9 | sphere | 18.46 | 6.54 | 1.4875 / 70.2 |  |
| 10 | sphere | -41.47 | 1.92 | air |  |
| 11 | sphere | -21.31 | 1.2 | 1.834 / 37.2 |  |
| 12 | sphere | 30.91 | 5.8 | 1.8467 / 23.8 |  |
| 13 | sphere | -26.32 | 1.2 | air |  |
| 14 | sphere | infinity | 8.43 | air | stop |
| 15 | sphere | 36.57 | 6.74 | 1.5174 / 52.4 |  |
| 16 | sphere | -23.27 | 1.2 | 1.8061 / 33.3 |  |
| 17 | sphere | -775.06 | d17 | air |  |
| 18 | sphere | 26.4 | 6.89 | 1.7725 / 49.6 |  |
| 19 | sphere | -116.39 | 0.15 | 1.5277 / 41.8 |  |
| 20 | even asphere | -153.64 | 5.99 | air |  |
| 21 | sphere | -33.84 | 4 | 1.8061 / 40.9 |  |
| 22 | sphere | 23.48 | 7.66 | air |  |
| 23 | sphere | -24.86 | 1.2 | 1.7725 / 49.6 |  |
| 24 | sphere | -30.94 | d24 | air |  |
| 25 | sphere | -36.34 | 5.78 | 1.5673 / 42.8 |  |
| 26 | sphere | -23.92 | d26 | air |  |
| 27 | even asphere | 19.42 | 5.5 | 1.491 / 57.6 |  |
| 28 | even asphere | 17 | d28 | air |  |
| 29 | even asphere | -62.36 | d29 | mirror |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | -8.381 | 0 | -9.298E-06 | 0 | -6.751E-10 | 0 | 1.937E-11 | 0 | -8.725E-15 | 0 | 0 | 0 | 0 |
| 27 | -1.931 | -4.007E-05 | 1.936E-05 | -2.225E-07 | -3.938E-08 | 1.452E-11 | 5.821E-11 | -3.026E-13 | -5.621E-14 | 9.059E-16 | 2.384E-17 | -5.513E-19 | -4.844E-22 |
| 28 | -1 | 2.824E-05 | -9.729E-06 | 8.55E-07 | -6.314E-08 | -6.488E-10 | 9.389E-11 | 8.333E-13 | -9.532E-14 | -3.688E-16 | 5.53E-17 | -6.85E-20 | -1.118E-20 |
| 29 | -2.222 | 7.497E-07 | -2.563E-07 | 7.706E-10 | 1.229E-11 | -3.661E-14 | -1.172E-15 | 1.657E-18 | 7.769E-20 | 1.856E-24 | -3.181E-24 | -7.85E-27 | 9.702E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 9.49 |  | 0.4745 | printed | Table 19, conditional expression (3) |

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
