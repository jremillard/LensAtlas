# Projection system with a curved mirror, 13 lenses, f/1.8

- lens: US8482851B2/example-6
- source: US8482851B2
- example: Example 6, in text.md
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

- Object at a distance of 0.121 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d21 | d25 | d26 |
|---|---|---|---|---|
| 1 | 2.68 | 9.03 | 194.01 | -406.37 |
| 2 | 4.07 | 8.47 | 193.18 | -450 |
| 3 | 6.77 | 7.37 | 191.58 | -582.77 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.5 | air |  |
| 3 | sphere | 35.69 | 9.81 | 1.497 / 81.5 |  |
| 4 | sphere | -49.05 | 0.4 | air |  |
| 5 | sphere | 26.74 | 9.73 | 1.497 / 81.5 |  |
| 6 | sphere | -36.45 | 3 | 1.834 / 37.2 |  |
| 7 | sphere | 108.26 | 4.68 | air |  |
| 8 | sphere | 1350.56 | 2 | 1.8052 / 25.4 |  |
| 9 | sphere | 20.34 | 7.27 | 1.4875 / 70.2 |  |
| 10 | sphere | -34.23 | 1.63 | air |  |
| 11 | sphere | -19.47 | 1.2 | 1.62 / 36.3 |  |
| 12 | sphere | 49.26 | 5.91 | 1.8467 / 23.8 |  |
| 13 | sphere | -29.56 | 4.63 | air |  |
| 14 | sphere | infinity | 4.1 | air | stop |
| 15 | sphere | 58.91 | 10 | 1.5174 / 52.4 |  |
| 16 | sphere | -24.8 | 1.2 | 1.834 / 37.2 |  |
| 17 | sphere | -411.76 | d17 | air |  |
| 18 | sphere | 38.61 | 4.92 | 1.6968 / 55.5 |  |
| 19 | sphere | -133.05 | 19.34 | air |  |
| 20 | sphere | -28.44 | 4 | 1.7725 / 49.6 |  |
| 21 | sphere | 95.7 | d21 | air |  |
| 22 | even asphere | -19.87 | 5.05 | 1.491 / 57.6 |  |
| 23 | even asphere | -20.26 | 2.13 | air |  |
| 24 | even asphere | 29.45 | 6.1 | 1.491 / 57.6 |  |
| 25 | even asphere | 30.16 | d25 | air |  |
| 26 | even asphere | -57.51 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 22 | -0.339 | 4.889E-04 | -6.351E-05 | 3.647E-06 | 1.516E-07 | -3.122E-09 | -4.232E-10 | -1.22E-11 | 5.517E-13 | 8.742E-14 | 5.637E-15 | 1.384E-16 | -2.236E-17 | -2.73E-19 | -1.726E-20 | 3.262E-22 | -3.525E-23 | 2.79E-25 | 1.947E-25 |
| 23 | -0.383 | 1.138E-03 | -1.102E-04 | 1.611E-06 | 1.165E-07 | 3.827E-09 | -5.044E-11 | -1.285E-11 | -6.182E-13 | 1.007E-15 | 2.141E-15 | 1.33E-16 | -1.705E-18 | -2.157E-20 | 5.914E-21 | -1.931E-23 | -9.903E-24 | -4.615E-25 | -2.541E-26 |
| 24 | -8.117 | 1.008E-03 | -7.669E-06 | -4.592E-07 | -1.672E-08 | -3.181E-10 | 2.679E-11 | -1.073E-12 | -5.61E-14 | 1.873E-15 | 8.325E-17 | 1.227E-18 | -3.113E-20 | 5.303E-22 | -1.521E-23 | -2.291E-24 | -1.689E-25 | -3.948E-27 | 3.226E-28 |
| 25 | -1 | 1.221E-04 | 6.167E-05 | -8.248E-07 | -1.445E-07 | -6.669E-10 | 1.543E-10 | 2.74E-12 | -7.427E-14 | -1.297E-15 | -4.695E-18 | -1.377E-18 | 3.823E-20 | 8.27E-23 | 4.062E-24 | 3.935E-26 | -3.943E-27 | -1.973E-28 | 1.347E-29 |
| 26 | -2.309 | -4.775E-06 | -2.074E-07 | 1.815E-10 | 1.201E-11 | -1.267E-15 | -1.021E-15 | 4.046E-19 | 5.419E-20 | -9.847E-23 | -2.097E-24 | 8.481E-27 | -3.054E-30 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 9.41 |  | 0.4705 | printed | Table 19, conditional expression (3) |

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
