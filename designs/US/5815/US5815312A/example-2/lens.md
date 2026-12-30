# Zoom viewfinder, angular magnification 0.4 to 1.4

- lens: US5815312A/example-2
- source: US5815312A
- example: Example 2 in text.md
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
| 1 | 0.4 | 25.1 | 11.87 | 0.79 | 1.15 |
| 2 | not given | 16.1 | 3.35 | 2.87 | 4.99 |
| 3 | 1.4 | 7.2 | 0.8 | 4.65 | 8.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.388 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 14.199 | d2 | air |  |
| 3 | 15.467 | 2.75 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -11.766 | 0.79 | air |  |
| 5 | 10.828 | 3.15 | 1.52542 / 55.78 | element 3 |
| 6 | -16.052 | d6 | air |  |
| 7 | 17.748 | 1 | 1.58423 / 30.49 | element 4, asphere |
| 8 | 4.52 | d8 | air |  |
| 9 | 80.406 | 15.29 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 1 | air |  |
| 11 | 13.146 | 29.5 | 1.52542 / 55.78 | element 6 |
| 12 | infinity | 1.25 | air |  |
| 13 | 14.857 | 2.2 | 1.52542 / 55.78 | element 7 |
| 14 | -42.24 | 18.5 | air | asphere |
| 15 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.8479E-04 | -4.0529E-05 | 3.6668E-06 | -1.191E-07 |
| 3 | 0 | -7.4546E-04 | 1.8434E-05 | -1.0038E-06 | 2.1474E-08 |
| 7 | 0 | 7.9196E-05 | 5.395E-06 | -6.0921E-07 | 2.6508E-08 |
| 9 | 0 | -1.3704E-04 | 1.1275E-04 | -1.0214E-05 | 3.5211E-07 |
| 14 | 0 | 6.3147E-05 | 7.4991E-08 | 1.2626E-08 | -2.0455E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | Example 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.4 |  | 0.055 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.52 to -0.40 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.25 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves as in
  the other examples of the patent.
- One misprint of the patent text is corrected here: the materials of the third and the fourth lens
  are exchanged. The patent text has 1.58423 / 30.49 for the third (positive) and 1.52542 / 55.78
  for the fourth (negative) lens. With them the light would leave with an error of 7 to 28 dioptres,
  and the magnification would be 0.34 to 1.28. Exchanged, both are as in the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
