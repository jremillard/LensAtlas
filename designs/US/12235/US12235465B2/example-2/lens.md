# Projection system with a curved mirror, 16 lenses, f/2.2

- lens: US12235465B2/example-2
- source: US12235465B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.506
- f_number: 2.2
- numerical_aperture: 0.2273
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 16 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 119 to 189 times. 11 surfaces are aspheric. All
faces share one axis; only one half of the field is used. The table gives 3 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12.55 from surface 1.
- Stop: surface 16.
- Numerical aperture at the object 0.2273.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.9), (0, 11.8).
- Image: the screen, at the last thickness.

| position | d20 | d28 | d34 | d35 |
|---|---|---|---|---|
| 1 | 90.17 | 13.43 | 109.77 | -425.3 |
| 2 | 89.04 | 14 | 110.33 | -327.53 |
| 3 | 90.74 | 13.15 | 109.48 | -503.56 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.06 | 1.5163 / 64.10 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | even asphere | 30.47 | 11.461 | 1.5533 / 71.68 |  |
| 4 | even asphere | -55.16 | 3.096 | air |  |
| 5 | sphere | 35.82 | 11.483 | 1.497 / 81.61 |  |
| 6 | sphere | -36.24 | 2 | 1.90366 / 31.32 |  |
| 7 | sphere | 30.13 | 0.2 | air |  |
| 8 | sphere | 19.1 | 6.817 | 1.497 / 81.61 |  |
| 9 | sphere | 124.25 | 1.592 | 1.92286 / 20.88 |  |
| 10 | sphere | 32.09 | 0.2 | air |  |
| 11 | even asphere | 28.78 | 3.399 | 1.6779 / 55.34 |  |
| 12 | even asphere | 100.78 | 4.706 | air |  |
| 13 | sphere | 1081.87 | 2.081 | 1.9027 / 31.01 |  |
| 14 | sphere | 26.54 | 4.514 | 1.86966 / 20.02 |  |
| 15 | sphere | -204.74 | -0.118 | air |  |
| 16 | sphere | infinity | 1.195 | air | stop |
| 17 | sphere | -67.05 | 1.502 | 1.7725 / 49.60 |  |
| 18 | sphere | 68.58 | 0.226 | air |  |
| 19 | sphere | 63.9 | 5.775 | 1.6398 / 34.47 |  |
| 20 | sphere | -29.94 | d20 | air |  |
| 21 | sphere | infinity | -45 | air |  |
| 22 | sphere | infinity | 0 | air |  |
| 23 | sphere | infinity | 45 | air |  |
| 24 | even asphere | 38.74 | 5.776 | 1.53113 / 55.75 |  |
| 25 | even asphere | 43.28 | 0.5 | air |  |
| 26 | sphere | 90 | 9.436 | 1.51633 / 64.14 |  |
| 27 | sphere | 240.98 | 4.001 | 1.71736 / 29.52 |  |
| 28 | sphere | 110.93 | d28 | air |  |
| 29 | even asphere | -103.05 | 6.916 | 1.53113 / 55.75 |  |
| 30 | even asphere | 69.36 | 1.063 | air |  |
| 31 | even asphere | 60.24 | 5.271 | 1.53113 / 55.75 |  |
| 32 | even asphere | 54.54 | 10.716 | air |  |
| 33 | sphere | -113.25 | 3.342 | 1.84666 / 23.78 |  |
| 34 | sphere | -242.53 | d34 | air |  |
| 35 | even asphere | -51.44 | d35 | mirror |  |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.08943E-06 | -4.49987E-09 | 5.41792E-11 | -4.12492E-13 | 1.98549E-15 | -7.08415E-18 | 1.83292E-20 | -2.86725E-23 | 1.94795E-26 |
| 4 | 0 | 1.09536E-05 | -2.54022E-09 | -7.64183E-11 | 8.54061E-13 | -5.69531E-15 | 2.223E-17 | -4.93143E-20 | 5.72512E-23 | -2.65318E-26 |
| 11 | 2.94817 | 2.13038E-05 | 7.76054E-08 | -3.24219E-09 | 8.98774E-11 | -1.33828E-12 | 1.24826E-14 | -6.98959E-17 | 2.16117E-19 | -2.78936E-22 |
| 12 | 0 | 5.27459E-05 | 4.10977E-07 | -1.06192E-08 | 2.86647E-10 | -4.41922E-12 | 4.29846E-14 | -2.51541E-16 | 8.11255E-19 | -1.07437E-21 |
| 24 | 0 | -3.25712E-05 | -1.42876E-08 | 3.75461E-11 | -1.16833E-13 | 3.18924E-16 | -5.29684E-19 | 6.02434E-22 | -4.14099E-25 | 1.17761E-28 |
| 25 | 0 | -4.488E-05 | 2.465E-08 | -4.4504E-11 | 1.93936E-13 | -5.26241E-16 | 8.25614E-19 | -7.02522E-22 | 2.95125E-25 | -4.70323E-29 |
| 29 | 0 | -2.77723E-05 | 1.15403E-07 | -1.90326E-10 | 1.92972E-13 | -1.31552E-16 | 6.06802E-20 | -1.80611E-23 | 3.10002E-27 | -2.3108E-31 |
| 30 | 0 | -2.98379E-05 | 1.301E-07 | -3.09543E-10 | 4.43897E-13 | -4.1126E-16 | 2.47454E-19 | -9.27901E-23 | 1.9568E-26 | -1.76337E-30 |
| 31 | 0 | 1.56511E-06 | 2.07181E-08 | -1.82484E-10 | 4.14819E-13 | -4.83451E-16 | 3.30665E-19 | -1.34478E-22 | 3.01429E-26 | -2.8672E-30 |
| 32 | 0 | 3.1963E-06 | -1.70615E-08 | -4.71529E-11 | 1.64437E-13 | -2.03802E-16 | 1.36306E-19 | -5.27951E-23 | 1.12403E-26 | -1.02474E-30 |
| 35 | -1.06068 | -6.97223E-07 | 1.69114E-09 | -1.83932E-12 | 1.18954E-15 | -4.94278E-19 | 1.32845E-22 | -2.23611E-26 | 2.14531E-30 | -8.95792E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.506 | mm | 0.01 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- A flat mirror folds the light. It is left out here: the path is drawn straight, with the same
  distances, and all signs behind it are turned.
- The table was read by an AI from the text of the patent and traced before it was taken.
