# Projection system with a curved mirror, 14 lenses, f/1.8

- lens: US8482851B2/example-4
- source: US8482851B2
- example: Example 4, in text.md
- type: projection lens
- elements: 16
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
optical system and projection display device using the same". 14 lenses make a real image of the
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
- Stop: surface 15.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d18 | d22 | d26 | d29 |
|---|---|---|---|---|
| 1 | 1.89 | 9.49 | 5.14 | -407.85 |
| 2 | 3.71 | 8.43 | 4.38 | -450 |
| 3 | 8.3 | 5.73 | 2.48 | -580.1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.5 | air |  |
| 3 | sphere | 33.66 | 10.16 | 1.497 / 81.5 |  |
| 4 | sphere | -51.1 | 0.4 | air |  |
| 5 | sphere | 25.9 | 9.7 | 1.497 / 81.5 |  |
| 6 | sphere | -34.35 | 1.2 | 1.834 / 37.2 |  |
| 7 | sphere | 116.75 | 8 | air |  |
| 8 | sphere | 781.29 | 1.2 | 1.8052 / 25.4 |  |
| 9 | sphere | 20.01 | 6.7 | 1.4875 / 70.2 |  |
| 10 | sphere | -35.76 | 1.68 | air |  |
| 11 | sphere | -19.79 | 1.2 | 1.7453 / 37.6 |  |
| 12 | sphere | 42.53 | 0.03 | air |  |
| 13 | sphere | 42.66 | 6.16 | 1.8467 / 23.8 |  |
| 14 | sphere | -26.43 | 1.49 | air |  |
| 15 | sphere | infinity | 4.68 | air | stop |
| 16 | sphere | 50.14 | 6.48 | 1.5174 / 52.4 |  |
| 17 | sphere | -24.22 | 1.2 | 1.8061 / 33.3 |  |
| 18 | sphere | -185.06 | d18 | air |  |
| 19 | sphere | 31.22 | 5.87 | 1.6257 / 60.2 |  |
| 20 | sphere | -129.26 | 15.9 | air |  |
| 21 | sphere | -30.43 | 1.2 | 1.81 / 45.2 |  |
| 22 | sphere | 43.49 | d22 | air |  |
| 23 | even asphere | -40.14 | 3 | 1.5101 / 56.2 |  |
| 24 | even asphere | -41.19 | 1.94 | air |  |
| 25 | sphere | -51.67 | 3.07 | 1.7001 / 30.0 |  |
| 26 | sphere | -42.07 | d26 | air |  |
| 27 | even asphere | 19.87 | 5.2 | 1.491 / 57.6 |  |
| 28 | even asphere | 19.33 | 212 | air |  |
| 29 | even asphere | -61.62 | d29 | mirror |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 23 | -2.388 | -3.219E-05 | -3.391E-05 | 3.896E-06 | 7.819E-08 | -5.737E-09 | -4.604E-10 | -1.274E-11 | 4.541E-13 | 7.841E-14 | 5.237E-15 | 1.442E-16 | -2.008E-17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | -5.279 | -1.094E-04 | -2.694E-05 | 4.413E-07 | 9.351E-08 | 2.032E-09 | -1.708E-10 | -1.627E-11 | -5.649E-13 | 1.156E-14 | 2.74E-15 | 1.555E-16 | -1.279E-18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | -1.005 | 2.717E-05 | 2.12E-05 | -1.265E-06 | -3.654E-08 | 4.209E-10 | 5.694E-11 | -8.98E-13 | -7.733E-14 | 9.043E-16 | 5.958E-17 | 1.146E-18 | -6.576E-21 | 1.231E-21 | 7.767E-24 | -1.888E-24 | -1.746E-25 | -4.588E-27 | 2.999E-28 |
| 28 | -1 | 8.334E-05 | 2.76E-05 | -4.76E-07 | -1.086E-07 | -6.347E-10 | 1.327E-10 | 2.211E-12 | -7.643E-14 | -1.001E-15 | 7.139E-18 | -1.213E-18 | 3.398E-20 | -1.226E-22 | -5.061E-25 | 9.698E-26 | 5.568E-27 | 7.903E-29 | -1.555E-30 |
| 29 | -2.375 | -4.533E-06 | -2.085E-07 | 5.35E-10 | 1.213E-11 | -2.87E-14 | -1.146E-15 | 1.474E-18 | 7.487E-20 | -1.149E-23 | -3.144E-24 | -6.89E-27 | 9.716E-29 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 9.52 |  | 0.476 | printed | Table 19, conditional expression (3) |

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
