# Zoom viewfinder, angular magnification 0.4 to 1.4

- lens: US5815312A/example-6
- source: US5815312A
- example: Example 6 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 25.1 to 7.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.4 times as large as without
it. The patent's title is "Real image type finder". Prisms are listed as plane blocks of glass, so
the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.1 | 12.06 | 0.79 | 1.37 |
| 2 | not given | 16.1 | 3.62 | 4.7 | 5.9 |
| 3 | 1.4 | 7.2 | 0.8 | 9.21 | 4.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.063 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 12.526 | d2 | air |  |
| 3 | 10.216 | 3.2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -11.986 | 0.8 | air |  |
| 5 | 21.096 | 2.31 | 1.52542 / 55.78 | element 3 |
| 6 | -15.568 | d6 | air | asphere |
| 7 | -19.001 | 1 | 1.58423 / 30.49 | element 4 |
| 8 | 6.416 | d8 | air | asphere |
| 9 | 21.74 | 1.89 | 1.52542 / 55.78 | element 5 |
| 10 | -16.491 | 13.5 | air |  |
| 11 | 14.004 | 29.5 | 1.52542 / 55.78 | element 6 |
| 12 | infinity | 1.1 | air |  |
| 13 | 19.488 | 2.1 | 1.52542 / 55.78 | element 7 |
| 14 | -24.966 | 18.6 | air | asphere |
| 15 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.8427 | 1.0679E-03 | -4.7304E-07 | 7.4103E-07 | 5.0363E-08 |
| 3 | -0.3049 | -7.3111E-04 | 2.4091E-05 | -1.5714E-06 | 3.3787E-08 |
| 6 | 1.1661 | 1.2261E-04 | -1.7182E-06 | -3.2823E-07 | 9.0569E-09 |
| 8 | -0.8244 | -8.1369E-05 | 6.473E-05 | -1.3979E-05 | 8.8415E-07 |
| 14 | 0.7564 | 3.5714E-05 | 1.9063E-06 | -6.7149E-08 | 9.3791E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | Example 6 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.4 |  | 0.055 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.27 to -0.16 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.27 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves as in
  the other examples of the patent.
- One misprint of the patent text is corrected here: the radius of surface 10 is -16.491, the patent
  text has 16.491. With it the light leaves nearly parallel and both magnifications are as printed,
  with the printed sign the light leaves with an error of 49 dioptres.
- The text calls surface 9 "r_8" a second time.
- The table was read by an AI from the text of the patent and traced before it was taken.
