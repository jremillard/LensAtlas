# Projection system with a curved mirror, 13 lenses, f/1.8

- lens: US8482851B2/example-7
- source: US8482851B2
- example: Example 7, in text.md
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

- Object at a distance of 0.1429 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.278.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d21 | d25 | d26 |
|---|---|---|---|---|
| 1 | 0.63 | 10.02 | 153.96 | -538.32 |
| 2 | 2.83 | 8.72 | 153.06 | -670 |
| 3 | 4.53 | 7.69 | 152.39 | -871.46 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.99 | air |  |
| 3 | sphere | 47.74 | 10.7 | 1.497 / 81.5 |  |
| 4 | sphere | -46.57 | 0.4 | air |  |
| 5 | sphere | 32.27 | 10.83 | 1.497 / 81.5 |  |
| 6 | sphere | -37.55 | 1.3 | 1.8 / 48.0 |  |
| 7 | sphere | 135.5 | 0.5 | air |  |
| 8 | sphere | 88.21 | 1.2 | 1.8052 / 25.4 |  |
| 9 | sphere | 23.31 | 17.7 | 1.4875 / 70.2 |  |
| 10 | sphere | -42.91 | 1.39 | air |  |
| 11 | sphere | -27.41 | 1.2 | 1.7354 / 28.5 |  |
| 12 | sphere | 36.56 | 6.99 | 1.8467 / 23.8 |  |
| 13 | sphere | -36.45 | 7.06 | air |  |
| 14 | sphere | infinity | 13.05 | air | stop |
| 15 | sphere | 59.35 | 7.36 | 1.5152 / 52.2 |  |
| 16 | sphere | -26.86 | 1.2 | 1.834 / 37.2 |  |
| 17 | sphere | 740.74 | d17 | air |  |
| 18 | sphere | 49.25 | 5.33 | 1.7487 / 53.1 |  |
| 19 | sphere | -133.46 | 21.08 | air |  |
| 20 | sphere | -34.14 | 4 | 1.7151 / 55.7 |  |
| 21 | sphere | 143.41 | d21 | air |  |
| 22 | even asphere | -26.06 | 5.9 | 1.491 / 57.6 |  |
| 23 | even asphere | -26.21 | 3.27 | air |  |
| 24 | even asphere | 36.68 | 7 | 1.491 / 57.6 |  |
| 25 | even asphere | 38.74 | d25 | air |  |
| 26 | even asphere | -62.01 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 22 | -0.364 | 3.675E-04 | -4.249E-05 | 1.612E-06 | 6.133E-08 | -1.062E-09 | -1.222E-10 | -2.941E-12 | 1.167E-13 | 1.526E-14 | 8.248E-16 | 1.7E-17 | -2.301E-18 | -2.36E-20 | -1.252E-21 | 1.987E-23 | -1.803E-24 | 1.198E-26 | 7.021E-27 |
| 23 | -0.098 | 8.179E-04 | -6.78E-05 | 7.879E-07 | 4.684E-08 | 1.342E-09 | -1.259E-11 | -3.09E-12 | -1.259E-13 | 2.081E-16 | 3.129E-16 | 1.629E-17 | -1.763E-19 | -1.867E-21 | 4.291E-22 | -1.176E-24 | -5.065E-25 | -1.981E-26 | -9.16E-28 |
| 24 | -7.855 | 7.308E-04 | -5.453E-06 | -2.551E-07 | -4.895E-09 | -1.078E-10 | 5.767E-12 | -3.227E-13 | -1.193E-14 | 3.702E-16 | 1.451E-17 | 1.905E-19 | -4.815E-21 | 2.447E-23 | -1.243E-24 | -1.403E-25 | -8.64E-27 | -1.695E-28 | 1.163E-29 |
| 25 | -1 | 1.232E-04 | 3.762E-05 | -4.093E-07 | -6.272E-08 | -2.708E-10 | 4.597E-11 | 7.13E-13 | -1.455E-14 | -2.232E-16 | -1.012E-18 | -1.755E-19 | 3.908E-21 | 5.109E-24 | 2.597E-25 | 2.07E-27 | -2.04E-28 | -8.485E-30 | 4.855E-31 |
| 26 | -2.413 | -6.895E-06 | -2.091E-07 | 1.985E-10 | 7.567E-12 | 7.128E-16 | -4.212E-16 | -6.019E-19 | 1.299E-21 | -4.194E-23 | -4.361E-25 | 1.661E-27 | 9.974E-30 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lt | L tan(θ) / I: L is the air-equivalent distance from the display to the first lens, θ the angle to the axis of the ray on its way to the screen, I the height of the display point | ray that leaves the display parallel to the axis, 11 mm from it, position 2 | 5.75 |  | 0.2875 | printed | Table 19, conditional expression (3) |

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
