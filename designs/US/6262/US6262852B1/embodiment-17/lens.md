# Zoom viewfinder, angular magnification 0.46 to 1.06

- lens: US6262852B1/embodiment-17
- source: US6262852B1
- example: Embodiment 17, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 1.06 times as large as
without it. The patent's title is "Real image mode finder and camera using the same". Prisms are
listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.46 | 22.2 | 7.5592 | 1.5274 | 2.3169 |
| 2 | not given | not given | 3.5598 | 2.7272 | 5.1162 |
| 3 | 1.06 | 9 | 0.703 | 0.7036 | 9.9966 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.2676 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 15.524 | d2 | air | asphere |
| 3 | 11.2589 | 1.6664 | 1.49241 / 57.66 | asphere |
| 4 | -12.2786 | d4 | air |  |
| 5 | 18.1719 | 1.4303 | 1.49241 / 57.66 |  |
| 6 | -23.531 | d6 | air | asphere |
| 7 | -34.6966 | 14.7996 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6 | 26.401 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7093 | air |  |
| 12 | 13.655 | 2.221 | 1.49241 / 57.66 | asphere |
| 13 | -31.5174 | 17.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2894 | 3.9522E-05 | 6.3305E-06 | -3.7298E-06 | 1.9064E-07 |
| 3 | 0.0249 | -4.0432E-04 | 3.3293E-06 | -1.2898E-06 | 6.7916E-08 |
| 6 | -7.7179 | -1.0422E-04 | -1.4186E-05 | 2.2062E-06 | -1.0352E-07 |
| 7 | -22.052 | -9.9439E-05 | -8.7133E-05 | 1.2266E-05 | -5.602E-07 |
| 12 | 1.8048 | -2.3929E-04 | 2.8311E-06 | -1.3325E-07 | 1.03E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.46 |  | 0.005 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.06 |  | 0.006 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
