# Projection system with a curved mirror, 13 lenses, f/1.8

- lens: US8482851B2/example-9
- source: US8482851B2
- example: Example 9, in text.md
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

- Object at a distance of -0.1055 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d18 | d24 | d26 | d27 |
|---|---|---|---|---|
| 1 | 15.14 | 4.66 | 155.46 | -537.35 |
| 2 | 16.26 | 5 | 154 | -662 |
| 3 | 17.27 | 5.3 | 152.68 | -850.91 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.5 | air |  |
| 3 | sphere | 33.04 | 10.94 | 1.4875 / 70.2 |  |
| 4 | sphere | -78.33 | 0.5 | air |  |
| 5 | sphere | 29.48 | 10.46 | 1.497 / 81.5 |  |
| 6 | sphere | -37.68 | 4 | 1.7725 / 49.6 |  |
| 7 | sphere | 206.29 | 8.61 | air |  |
| 8 | sphere | 81.95 | 1.15 | 1.8052 / 25.4 |  |
| 9 | sphere | 21.46 | 6.7 | 1.4875 / 70.2 |  |
| 10 | sphere | -32.86 | 2.76 | air |  |
| 11 | sphere | -20.1 | 1.15 | 1.834 / 37.2 |  |
| 12 | sphere | 58.33 | 0.04 | air |  |
| 13 | sphere | 60.63 | 3.86 | 1.8467 / 23.8 |  |
| 14 | sphere | -37.48 | -1 | air |  |
| 15 | sphere | infinity | 4.5 | air | stop |
| 16 | sphere | 49.13 | 5.61 | 1.4875 / 70.2 |  |
| 17 | sphere | -38.1 | 1.3 | 1.8061 / 33.3 |  |
| 18 | sphere | -62.83 | d18 | air |  |
| 19 | sphere | 30.48 | 6.01 | 1.713 / 53.9 |  |
| 20 | sphere | 100.09 | 12.87 | air |  |
| 21 | sphere | -108.19 | 1.45 | 1.7995 / 42.2 |  |
| 22 | sphere | 28.68 | 2.87 | air |  |
| 23 | sphere | 58.18 | 3.65 | 1.7618 / 26.5 |  |
| 24 | sphere | 433.44 | d24 | air |  |
| 25 | even asphere | 17.67 | 6 | 1.491 / 57.6 |  |
| 26 | even asphere | 14.87 | d26 | air |  |
| 27 | even asphere | -62.81 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 | -4.067 | -1.252E-04 | 8.454E-05 | -5.821E-06 | 8.496E-08 | 1.484E-09 | 2.626E-12 | -9.77E-13 | -2.774E-14 | 4.245E-16 | -5.781E-18 | -5.294E-18 | 4.202E-19 | -1.83E-21 | -2.098E-22 | -4.57E-24 | -7.18E-25 | 5.946E-26 | -9.444E-28 |
| 26 | -1.087 | 6.602E-06 | -3.152E-05 | 9.996E-07 | -6.329E-08 | 6.787E-10 | 6.533E-11 | 3.183E-13 | -3.415E-14 | -3.171E-16 | -5.463E-17 | -5.787E-18 | 1.893E-19 | 5.333E-21 | 1.441E-22 | -7.199E-25 | -2.539E-25 | -1.941E-26 | 6.482E-28 |
| 27 | -2.688 | -7.023E-06 | -4.388E-07 | 4.27E-09 | -3.356E-11 | 2.054E-13 | 4.721E-16 | -4.708E-18 | -8.186E-21 | -2.925E-23 | -1.255E-23 | -5.918E-25 | 4.352E-27 | 6.079E-29 | 1.303E-31 | 1.026E-33 | -7.651E-35 | -5.863E-37 | 7.347E-39 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 5.72 |  | 0.286 | printed | Table 19, conditional expression (3) |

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
