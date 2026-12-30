# Projection system with a curved mirror, 17 lenses, f/1.6

- lens: US12235465B2/example-3
- source: US12235465B2
- example: Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.312
- f_number: 1.6
- numerical_aperture: 0.3125
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 17 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 130 to 243 times. 9 surfaces are aspheric. All
faces share one axis; only one half of the field is used. The table gives 3 screen distances.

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
- Numerical aperture at the object 0.3125.
- Fields, object height in mm as (x, y): (0, 3.8), (0, 7.6), (0, 11.28).
- Image: the screen, at the last thickness.

| position | d22 | d27 | d36 | d37 |
|---|---|---|---|---|
| 1 | 69.44 | 6.67 | 119.25 | -411.8 |
| 2 | 73.28 | 1.84 | 120.24 | -336.5 |
| 3 | 64.99 | 12.33 | 118.04 | -599.54 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.86 | 1.5163 / 64.10 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 50.77 | 6.111 | 1.84666 / 23.78 |  |
| 4 | sphere | -102.01 | 0.634 | air |  |
| 5 | sphere | 35.37 | 6.373 | 1.48749 / 70.24 |  |
| 6 | sphere | -523.46 | 0.2 | air |  |
| 7 | sphere | 28.11 | 7.375 | 1.48749 / 70.24 |  |
| 8 | sphere | -26.92 | 1.5 | 1.84666 / 23.78 |  |
| 9 | sphere | 16.25 | 0.2 | air |  |
| 10 | sphere | 15.87 | 7.72 | 1.48749 / 70.24 |  |
| 11 | sphere | -18.55 | 1.5 | 1.84666 / 23.78 |  |
| 12 | sphere | 101.47 | 0.2 | air |  |
| 13 | even asphere | 27.3 | 5.258 | 1.68948 / 31.02 |  |
| 14 | even asphere | -21.15 | 0.2 | air |  |
| 15 | sphere | -51.16 | 1.5 | 1.90366 / 31.34 |  |
| 16 | sphere | 16.69 | 5.09 | 1.84666 / 23.78 |  |
| 17 | sphere | -28.77 | -1.055 | air |  |
| 18 | sphere | infinity | 1.555 | air | stop |
| 19 | sphere | -38.97 | 1.038 | 1.83481 / 42.71 |  |
| 20 | sphere | 30.71 | 14.474 | air |  |
| 21 | sphere | -128.59 | 3.085 | 1.84666 / 23.78 |  |
| 22 | sphere | -39.61 | d22 | air |  |
| 23 | sphere | infinity | -35 | air |  |
| 24 | sphere | infinity | 0 | air |  |
| 25 | sphere | infinity | 35 | air |  |
| 26 | even asphere | 48.76 | 6 | 1.53113 / 55.75 |  |
| 27 | even asphere | 41.05 | d27 | air |  |
| 28 | sphere | 94.56 | 3 | 1.84666 / 23.78 |  |
| 29 | sphere | 63.02 | 10 | 1.68893 / 31.08 |  |
| 30 | sphere | 141.6 | 0.5 | air |  |
| 31 | even asphere | 58.36 | 6.4 | 1.53113 / 55.75 |  |
| 32 | even asphere | 62.23 | 14.821 | air |  |
| 33 | even asphere | 149.84 | 6 | 1.53113 / 55.75 |  |
| 34 | even asphere | 49.88 | 14.913 | air |  |
| 35 | sphere | -164.35 | 3 | 1.90366 / 31.34 |  |
| 36 | sphere | 173.92 | d36 | air |  |
| 37 | even asphere | -57.88 | d37 | mirror |  |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | -1.53395 | -7.13761E-06 | -1.04166E-06 | 6.21981E-08 | -2.19451E-09 | 4.79661E-11 | -6.57823E-13 | 5.49431E-15 | -2.5487E-17 | 5.01106E-20 |
| 14 | 0 | 1.52146E-05 | -2.75373E-07 | 2.21133E-08 | -9.77636E-10 | 2.5182E-11 | -3.92612E-13 | 3.64202E-15 | -1.84728E-17 | 3.92928E-20 |
| 26 | 0 | 8.23069E-07 | -5.60267E-08 | 1.0855E-10 | -9.56701E-14 | -2.28974E-18 | 9.25671E-20 | -9.45577E-23 | 4.32918E-26 | -8.12555E-30 |
| 27 | 0 | 3.36971E-06 | -8.80457E-08 | 2.27532E-10 | -3.63635E-13 | 3.88477E-16 | -2.79438E-19 | 1.29558E-22 | -3.48184E-26 | 4.05114E-30 |
| 31 | 0 | -1.41222E-05 | 8.65434E-08 | -1.99659E-10 | 2.5159E-13 | -1.9114E-16 | 8.76057E-20 | -2.27636E-23 | 2.7563E-27 | -6.57686E-32 |
| 32 | 0 | -2.11105E-05 | 1.5038E-07 | -3.94211E-10 | 5.71333E-13 | -5.14453E-16 | 2.94577E-19 | -1.04757E-22 | 2.11806E-26 | -1.8687E-30 |
| 33 | 0 | 2.39693E-05 | -1.13389E-08 | -7.96189E-11 | 2.03185E-13 | -2.50062E-16 | 1.81449E-19 | -7.84292E-23 | 1.86971E-26 | -1.89533E-30 |
| 34 | 0 | 1.80129E-05 | -3.42863E-08 | -1.80203E-11 | 1.18768E-13 | -1.75777E-16 | 1.3702E-19 | -6.05467E-23 | 1.42797E-26 | -1.39365E-30 |
| 37 | -1.06883 | 1.84457E-07 | -8.75173E-11 | 9.85365E-15 | 7.45769E-18 | -5.44226E-21 | 1.66918E-24 | -2.79313E-28 | 2.47696E-32 | -9.13006E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.312 | mm | 0.00925 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- A flat mirror folds the light. It is left out here: the path is drawn straight, with the same
  distances, and all signs behind it are turned.
- The table was read by an AI from the text of the patent and traced before it was taken.
