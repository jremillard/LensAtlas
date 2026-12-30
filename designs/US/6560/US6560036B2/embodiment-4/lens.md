# Zoom viewfinder, angular magnification 0.4 to 1.54

- lens: US6560036B2/embodiment-4
- source: US6560036B2
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.54 times as large as without
it. The patent's title is "Real image type view finder". Prisms are listed as plane blocks of glass,
so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 16.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.1 | 0.7908 | 2.2947 | 9.3593 |
| 2 | not given | not given | 5.0016 | 1.179 | 6.2643 |
| 3 | 1.54 | 6.2 | 6.3473 | 5.0483 | 1.0492 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5506 | 2.5564 | 1.49241 / 57.66 |  |
| 2 | -14.8659 | d2 | air | asphere |
| 3 | -16.5413 | 0.9 | 1.58423 / 30.49 |  |
| 4 | 20.8906 | d4 | air | asphere |
| 5 | -7.5695 | 0.8 | 1.58423 / 30.49 |  |
| 6 | 17.8335 | d6 | air |  |
| 7 | 8.47 | 3.5 | 1.49241 / 57.66 | asphere |
| 8 | -8.045 | 1.5988 | air | asphere |
| 9 | infinity | 15.8 | 1.52542 / 55.78 |  |
| 10 | infinity | 3.0655 | air |  |
| 11 | infinity | 2.1 | air |  |
| 12 | 29.8896 | 27.4991 | 1.52542 / 55.78 |  |
| 13 | infinity | 0.6991 | air |  |
| 14 | 19.8152 | 2.3505 | 1.49241 / 57.66 |  |
| 15 | -22.7187 | 16.5 | air | asphere |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.5632 | -1.6283E-05 | 6.5852E-07 | -3.8706E-08 | 1.0413E-09 |
| 4 | -1.2812 | -8.756E-04 | -1.0971E-05 | 2.0548E-06 | -8.6194E-08 |
| 7 | -2.3737 | 1.2104E-04 | -2.6389E-05 | 2.0345E-06 | -1.2819E-08 |
| 8 | -0.2486 | 5.0207E-04 | -4.4132E-06 | -4.8835E-07 | 6.7496E-08 |
| 15 | -8.6172 | -4.7758E-05 | 3.15E-06 | -1.6131E-07 | 3.4949E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.54 |  | 0.0062 | printed | head of the table |
| fe | focal length of surfaces 9 to 15 |  | 21 | mm | 0.084 | printed | printed with the table |
| f1 | focal length of surfaces 1 to 2 |  | 16.7819 | mm | 0.067128 | printed | printed with the table |
| f2 | focal length of surfaces 3 to 4 |  | -15.6625 | mm | 0.06265 | printed | printed with the table |
| f3 | focal length of surfaces 5 to 6 |  | -8.9912 | mm | 0.035965 | printed | printed with the table |
| f4 | focal length of surfaces 7 to 8 |  | 9.0092 | mm | 0.036037 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- The table was read by a program and not by a person.
