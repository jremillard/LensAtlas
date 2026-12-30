# Projection system with a curved mirror, 14 lenses, f/1.8

- lens: US12235465B2/example-1
- source: US12235465B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.07
- f_number: 1.8
- numerical_aperture: 0.2778
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 14 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 115 to 197 times. 11 surfaces are aspheric. All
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
- Numerical aperture at the object 0.2778.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.9), (0, 11.8).
- Image: the screen, at the last thickness.

| position | d20 | d24 | d30 | d31 |
|---|---|---|---|---|
| 1 | 52.86 | 13.31 | 123.01 | -342.29 |
| 2 | 46.28 | 18.98 | 123.92 | -275 |
| 3 | 59.99 | 6.99 | 122.2 | -442.61 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.06 | 1.5163 / 64.10 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | even asphere | 58.49 | 10.072 | 1.5533 / 71.68 |  |
| 4 | even asphere | -29.84 | 0.1 | air |  |
| 5 | sphere | 24.86 | 13.836 | 1.497 / 81.61 |  |
| 6 | sphere | -33.43 | 1.5 | 1.90366 / 31.32 |  |
| 7 | sphere | 19.99 | 0.1 | air |  |
| 8 | sphere | 16.41 | 6.253 | 1.497 / 81.61 |  |
| 9 | sphere | 4597.35 | 1.686 | 1.92286 / 20.88 |  |
| 10 | sphere | 31.27 | 0.205 | air |  |
| 11 | even asphere | 26.18 | 2.757 | 1.69304 / 52.93 |  |
| 12 | even asphere | 57.32 | 0.799 | air |  |
| 13 | sphere | 45.81 | 3 | 1.9027 / 31.01 |  |
| 14 | sphere | 24.79 | 7.615 | 1.86966 / 20.02 |  |
| 15 | sphere | -45.66 | -1.13 | air |  |
| 16 | sphere | infinity | 5.132 | air | stop |
| 17 | sphere | 195.8 | 3.998 | 1.7725 / 49.62 |  |
| 18 | sphere | 23.01 | 2.357 | air |  |
| 19 | sphere | -3098.68 | 6.954 | 1.5927 / 35.45 |  |
| 20 | sphere | -40.6 | d20 | air |  |
| 21 | sphere | infinity | -25 | air |  |
| 22 | sphere | infinity | 25 | air |  |
| 23 | even asphere | -495.78 | 6.195 | 1.53113 / 55.75 |  |
| 24 | even asphere | -205.29 | d24 | air |  |
| 25 | even asphere | -52.08 | 5.459 | 1.53113 / 55.75 |  |
| 26 | even asphere | 79.72 | 3.567 | air |  |
| 27 | even asphere | 830.74 | 4.69 | 1.53113 / 55.75 |  |
| 28 | even asphere | 493.23 | 8.303 | air |  |
| 29 | sphere | -121.76 | 3 | 1.79999 / 29.84 |  |
| 30 | sphere | 346.02 | d30 | air |  |
| 31 | even asphere | -60.04 | d31 | mirror |  |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.31295E-05 | -1.04798E-08 | 3.43862E-11 | 1.22009E-13 | -1.68883E-15 | 6.8572E-18 | -1.13908E-20 | 3.25556E-24 | 6.418E-27 |
| 4 | 0 | 2.062E-05 | 1.35785E-08 | -2.71281E-10 | 2.93923E-12 | -1.82216E-14 | 6.83178E-17 | -1.51871E-19 | 1.82083E-22 | -8.99391E-26 |
| 11 | 1.80123 | 3.82315E-05 | -3.41529E-07 | 4.58156E-09 | -9.49302E-11 | 1.50396E-12 | -1.41019E-14 | 7.5738E-17 | -2.10422E-19 | 2.62837E-22 |
| 12 | 0 | 5.34073E-05 | -1.86081E-07 | 8.44515E-09 | -2.24707E-10 | 4.18426E-12 | -4.82521E-14 | 3.4465E-16 | -1.41155E-18 | 2.64923E-21 |
| 23 | 0 | -1.59319E-05 | -6.35804E-09 | 2.90244E-10 | -1.15222E-12 | 2.37192E-15 | -2.95223E-18 | 2.23261E-21 | -9.46012E-25 | 1.71942E-28 |
| 24 | 0 | -1.61442E-05 | -2.55922E-08 | 3.18101E-10 | -9.72244E-13 | 1.62914E-15 | -1.68315E-18 | 1.06917E-21 | -3.83709E-25 | 5.95007E-29 |
| 25 | 0 | 3.64853E-05 | -1.29127E-07 | 2.91035E-10 | -3.74826E-13 | 2.62556E-16 | -6.64277E-20 | -3.20684E-23 | 2.62999E-26 | -5.24341E-30 |
| 26 | 0 | -1.40866E-05 | 9.4703E-08 | -3.60727E-10 | 7.78206E-13 | -1.06725E-15 | 9.37353E-19 | -5.08126E-22 | 1.54584E-25 | -2.0188E-29 |
| 27 | 0 | -2.65752E-05 | 9.62917E-08 | -1.49945E-10 | 1.31916E-13 | -5.50909E-17 | -1.49823E-20 | 2.77978E-23 | -1.07469E-26 | 1.2629E-30 |
| 28 | 0 | 2.06308E-06 | -1.39861E-08 | -2.72118E-11 | 2.39131E-13 | -4.66966E-16 | 4.40842E-19 | -2.27226E-22 | 6.19308E-26 | -7.03858E-30 |
| 31 | -0.964609 | -7.93484E-08 | 2.73356E-10 | -1.88194E-13 | 6.96689E-17 | -1.61579E-20 | 2.39261E-24 | -2.20895E-28 | 1.16225E-32 | -2.67335E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.07 | mm | 0.00828 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- A flat mirror folds the light. It is left out here: the path is drawn straight, with the same
  distances, and all signs behind it are turned.
- The table was read by an AI from the text of the patent and traced before it was taken.
