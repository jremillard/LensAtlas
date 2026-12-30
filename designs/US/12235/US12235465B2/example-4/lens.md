# Projection system with a curved mirror, 17 lenses, f/1.8

- lens: US12235465B2/example-4
- source: US12235465B2
- example: Example 4, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 2.326
- f_number: 1.8
- numerical_aperture: 0.2778
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 17 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 130 to 243 times. 9 surfaces are aspheric. All
faces share one axis; only one half of the field is used. The table gives 4 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12.49 from surface 1.
- Stop: surface 18.
- Numerical aperture at the object 0.2778.
- Fields, object height in mm as (x, y): (0, 3.8), (0, 7.6), (0, 11.28).
- Image: the screen, at the last thickness.

| position | d18 | d20 | d22 | d23 | d27 | d36 | d37 |
|---|---|---|---|---|---|---|---|
| 1 | 2.05 | 6.75 | 12.27 | 60.36 | 7.15 | 118.05 | -411.8 |
| 2 | 2.05 | 6.75 | 12.27 | 64.72 | 1.82 | 119.02 | -336.3 |
| 3 | 2.05 | 6.75 | 12.27 | 56.88 | 11.69 | 116.99 | -600.83 |
| 4 | 1.22 | 7.95 | 11.87 | 60.36 | 7.15 | 118.05 | -432.39 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.86 | 1.5163 / 64.10 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 66 | 5.791 | 1.84666 / 23.78 |  |
| 4 | sphere | -71.87 | 0.2 | air |  |
| 5 | sphere | 33.87 | 5.59 | 1.48749 / 70.24 |  |
| 6 | sphere | -186.34 | 0.2 | air |  |
| 7 | sphere | 33.62 | 7.278 | 1.48749 / 70.24 |  |
| 8 | sphere | -26.3 | 1.5 | 1.84666 / 23.78 |  |
| 9 | sphere | 16.53 | 0.2 | air |  |
| 10 | sphere | 15.92 | 7.698 | 1.48749 / 70.24 |  |
| 11 | sphere | -19.47 | 1.5 | 1.84666 / 23.78 |  |
| 12 | sphere | 80.03 | 0.2 | air |  |
| 13 | even asphere | 27.86 | 5.428 | 1.68948 / 31.02 |  |
| 14 | even asphere | -21.34 | 0.2 | air |  |
| 15 | sphere | -40.73 | 1.5 | 1.90366 / 31.34 |  |
| 16 | sphere | 14.28 | 5.477 | 1.84666 / 23.78 |  |
| 17 | sphere | -42.06 | -0.723 | air |  |
| 18 | sphere | infinity | d18 | air | stop |
| 19 | sphere | -53.61 | 1 | 1.83481 / 42.71 |  |
| 20 | sphere | 41.26 | d20 | air |  |
| 21 | sphere | -74.01 | 3.142 | 1.84666 / 23.78 |  |
| 22 | sphere | -28.45 | d22 | air |  |
| 23 | sphere | infinity | d23 | air |  |
| 24 | sphere | infinity | -35 | air |  |
| 25 | sphere | infinity | 35 | air |  |
| 26 | even asphere | 47.55 | 6 | 1.53113 / 55.75 |  |
| 27 | even asphere | 40.35 | d27 | air |  |
| 28 | sphere | 85.17 | 3.095 | 1.84666 / 23.78 |  |
| 29 | sphere | 63.92 | 10 | 1.68893 / 31.08 |  |
| 30 | sphere | 126.04 | 0.5 | air |  |
| 31 | even asphere | 49.67 | 6.4 | 1.53113 / 55.75 |  |
| 32 | even asphere | 53.15 | 16.1 | air |  |
| 33 | even asphere | 153.08 | 6 | 1.53113 / 55.75 |  |
| 34 | even asphere | 50.64 | 14.14 | air |  |
| 35 | sphere | -186.7 | 3 | 1.90366 / 31.34 |  |
| 36 | sphere | 145.19 | d36 | air |  |
| 37 | even asphere | -56.79 | d37 | mirror |  |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | -0.737987 | -1.9884E-06 | -1.02912E-06 | 6.21047E-08 | -2.19438E-09 | 4.79744E-11 | -6.57778E-13 | 5.49336E-15 | -2.5502E-17 | 5.03261E-20 |
| 14 | 0 | 1.15262E-05 | -2.56569E-07 | 2.21465E-08 | -9.77367E-10 | 2.51783E-11 | -3.92691E-13 | 3.64219E-15 | -1.84581E-17 | 3.9265E-20 |
| 26 | 0 | 1.95171E-06 | -5.79023E-08 | 1.06364E-10 | -7.29356E-14 | -6.87698E-17 | 1.93714E-19 | -1.79792E-22 | 8.07943E-26 | -1.48422E-29 |
| 27 | 0 | 5.15364E-06 | -9.2818E-08 | 2.38025E-10 | -3.81293E-13 | 4.07372E-16 | -2.91041E-19 | 1.32899E-22 | -3.49083E-26 | 3.93972E-30 |
| 31 | 0 | -1.40186E-05 | 8.58875E-08 | -1.9804E-10 | 2.48241E-13 | -1.86525E-16 | 8.28766E-20 | -1.93653E-23 | 1.36211E-27 | 1.67493E-31 |
| 32 | 0 | -2.19476E-05 | 1.57644E-07 | -4.20311E-10 | 6.24877E-13 | -5.83007E-16 | 3.49929E-19 | -1.31931E-22 | 2.8532E-26 | -2.70496E-30 |
| 33 | 0 | 2.35653E-05 | -5.41669E-09 | -1.02321E-10 | 2.47441E-13 | -3.00289E-16 | 2.16025E-19 | -9.24675E-23 | 2.16822E-26 | -2.12926E-30 |
| 34 | 0 | 1.77002E-05 | -2.71395E-08 | -5.07979E-11 | 1.91065E-13 | -2.68962E-16 | 2.11174E-19 | -9.63216E-23 | 2.38104E-26 | -2.45742E-30 |
| 37 | -1.06873 | 1.48865E-07 | -6.64118E-12 | -6.63623E-14 | 5.02653E-17 | -2.10108E-20 | 5.35476E-24 | -8.27472E-28 | 7.12133E-32 | -2.6199E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.326 | mm | 0.0093 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- A flat mirror folds the light. It is left out here: the path is drawn straight, with the same
  distances, and all signs behind it are turned.
- The patent prints "Reflection surface" at surface 24, one line above its place in example 3. With
  the mirror behind the distance of -35 mm the picture is sharp at all positions; as printed it is
  not. The fourth position is the standard distance with the picture made larger by the zoom group.
- The table was read by an AI from the text of the patent and traced before it was taken.
