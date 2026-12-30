# Projection system with a curved mirror, 13 lenses, f/1.8

- lens: US8482851B2/example-5
- source: US8482851B2
- example: Example 5, in text.md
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

- Object at a distance of 0.0644 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d21 | d25 | d26 |
|---|---|---|---|---|
| 1 | 2.95 | 10.31 | 207.86 | -405.55 |
| 2 | 4.64 | 9.64 | 206.85 | -450 |
| 3 | 7.97 | 8.31 | 204.85 | -584.85 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.5 | air |  |
| 3 | sphere | 36.08 | 9.86 | 1.497 / 81.5 |  |
| 4 | sphere | -49.2 | 0.4 | air |  |
| 5 | sphere | 26.83 | 9.87 | 1.497 / 81.5 |  |
| 6 | sphere | -36.81 | 1.3 | 1.834 / 37.2 |  |
| 7 | sphere | 111.77 | 6.95 | air |  |
| 8 | sphere | 176.23 | 1.82 | 1.8052 / 25.4 |  |
| 9 | sphere | 20.27 | 6.79 | 1.4875 / 70.2 |  |
| 10 | sphere | -42.48 | 1.91 | air |  |
| 11 | sphere | -19.91 | 1.2 | 1.62 / 36.3 |  |
| 12 | sphere | 50.65 | 5.54 | 1.8467 / 23.8 |  |
| 13 | sphere | -29.81 | 2.64 | air |  |
| 14 | sphere | infinity | 4.35 | air | stop |
| 15 | sphere | 58.22 | 5.42 | 1.5174 / 52.4 |  |
| 16 | sphere | -25.4 | 1.2 | 1.834 / 37.2 |  |
| 17 | sphere | -639.21 | d17 | air |  |
| 18 | sphere | 39.15 | 4.99 | 1.6968 / 55.5 |  |
| 19 | sphere | -132.19 | 19.03 | air |  |
| 20 | sphere | -28.49 | 1.3 | 1.7725 / 49.6 |  |
| 21 | sphere | 141.45 | d21 | air |  |
| 22 | even asphere | -19.74 | 5.05 | 1.491 / 57.6 |  |
| 23 | even asphere | -21.48 | 4.54 | air |  |
| 24 | even asphere | 24.61 | 6.1 | 1.491 / 57.6 |  |
| 25 | even asphere | 24.44 | d25 | air |  |
| 26 | even asphere | -61.53 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 22 | -0.313 | 3.721E-04 | -7.226E-05 | 3.428E-06 | 1.457E-07 | -3.253E-09 | -4.31E-10 | -1.289E-11 | 5.151E-13 | 8.758E-14 | 5.896E-15 | 1.727E-16 | -1.984E-17 | -9.386E-20 | -1.127E-20 | -8.204E-22 | -3.864E-23 | -2.336E-25 | 2.011E-25 |
| 23 | -0.056 | 8.364E-04 | -1.049E-04 | 1.675E-06 | 1.277E-07 | 3.809E-09 | -8.75E-11 | -1.545E-11 | -7.225E-13 | -7.186E-16 | 2.267E-15 | 1.498E-16 | -7.021E-19 | 4.622E-20 | 1.435E-21 | -4.248E-23 | -8.304E-24 | -5.572E-25 | -1.734E-26 |
| 24 | -6.066 | 9.221E-04 | -2.772E-06 | -7.445E-07 | -1.975E-08 | -4.771E-11 | 3.415E-11 | -1.101E-12 | -6.241E-14 | 1.689E-15 | 8.026E-17 | 1.288E-18 | -2.427E-20 | 6.156E-22 | -1.465E-23 | -2.379E-24 | -1.734E-25 | -3.945E-27 | 3.21E-28 |
| 25 | -1.091 | 4.004E-04 | 3.206E-05 | -6.774E-07 | -1.208E-07 | -4.681E-10 | 1.458E-10 | 2.415E-12 | -8.042E-14 | -1.283E-15 | 1.651E-19 | -1.258E-18 | 3.653E-20 | 9.271E-23 | 6.637E-24 | 1.403E-25 | -1.53E-27 | -2.382E-28 | 5.865E-30 |
| 26 | -2.635 | -7.82E-06 | -2.393E-07 | 8.568E-10 | 1.457E-11 | -3.177E-14 | -1.314E-15 | 5.387E-19 | 7.33E-20 | 2.989E-23 | -2.449E-24 | -4.611E-27 | 5.347E-29 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 9.54 |  | 0.477 | printed | Table 19, conditional expression (3) |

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
