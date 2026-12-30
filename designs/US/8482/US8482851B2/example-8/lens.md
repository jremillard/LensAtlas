# Projection system with a curved mirror, 13 lenses, f/1.8

- lens: US8482851B2/example-8
- source: US8482851B2
- example: Example 8, in text.md
- type: projection lens
- elements: 15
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
optical system and projection display device using the same". 13 lenses make a real image of the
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

- Object at a distance of -0.0203 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d23 | d25 | d26 |
|---|---|---|---|---|
| 1 | 0.93 | 0.83 | 161.68 | -555.49 |
| 2 | 2.2 | 1.24 | 160 | -680 |
| 3 | 3.48 | 1.86 | 158.1 | -873.04 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.75 | air |  |
| 3 | sphere | 24.73 | 17 | 1.497 / 81.5 |  |
| 4 | sphere | -565.19 | 0.3 | air |  |
| 5 | sphere | 25.49 | 11.46 | 1.497 / 81.5 |  |
| 6 | sphere | -26.86 | 4 | 1.834 / 37.2 |  |
| 7 | sphere | 165.27 | 0.73 | air |  |
| 8 | sphere | 81.13 | 2.45 | 1.8052 / 25.4 |  |
| 9 | sphere | 17.37 | 7.24 | 1.5638 / 60.7 |  |
| 10 | sphere | -33.04 | 1.56 | air |  |
| 11 | sphere | -17.61 | 1.2 | 1.7725 / 49.6 |  |
| 12 | sphere | 57.87 | 4.93 | 1.8467 / 23.8 |  |
| 13 | sphere | -31.34 | 2.92 | air |  |
| 14 | sphere | infinity | 15.52 | air | stop |
| 15 | sphere | 49.23 | 9.13 | 1.5163 / 64.1 |  |
| 16 | sphere | -33.78 | 1.5 | 1.8061 / 33.3 |  |
| 17 | sphere | -100.03 | d17 | air |  |
| 18 | sphere | 28.34 | 19.17 | 1.5163 / 64.1 |  |
| 19 | sphere | -59.47 | 4.44 | air |  |
| 20 | sphere | -37.13 | 4 | 1.7725 / 49.6 |  |
| 21 | sphere | 27.55 | 5.33 | air |  |
| 22 | sphere | -193.54 | 3.29 | 1.6727 / 32.1 |  |
| 23 | sphere | -54.37 | d23 | air |  |
| 24 | even asphere | 19.97 | 6.41 | 1.491 / 57.6 |  |
| 25 | even asphere | 16.88 | d25 | air |  |
| 26 | even asphere | -63.36 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | -3.683 | 1.092E-04 | 1.411E-05 | -7.403E-07 | -1.48E-08 | 2.713E-10 | 3.003E-11 | 1.373E-14 | -2.477E-14 | -2.033E-16 | 4.069E-18 | -2.018E-18 | 8.489E-20 |
| 25 | -2.507 | 1.812E-04 | -1.245E-05 | 6.403E-07 | -2.979E-08 | -3.324E-10 | 3.028E-11 | 3.295E-13 | -1.737E-14 | 3.223E-17 | -1.098E-18 | -1.596E-18 | 5.353E-20 |
| 26 | -2.083 | -2.376E-06 | -1.972E-07 | -8.634E-11 | 6.388E-12 | -1.532E-15 | -3.717E-16 | 6.298E-19 | 1.742E-20 | -3.213E-23 | -1.6E-24 | -1.559E-26 | 1.447E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 5.56 |  | 0.278 | printed | Table 19, conditional expression (3) |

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
