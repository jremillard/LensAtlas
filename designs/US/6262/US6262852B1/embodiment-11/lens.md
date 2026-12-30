# Zoom viewfinder, angular magnification 0.4 to 1.04

- lens: US6262852B1/embodiment-11
- source: US6262852B1
- example: Embodiment 11, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.04 times as large as without
it. The patent's title is "Real image mode finder and camera using the same". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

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
| 1 | 0.4 | 24.9 | 7.0631 | 0.9192 | 0.8 |
| 2 | not given | not given | 3.1893 | 1.8213 | 2.4629 |
| 3 | 1.04 | 9 | 0.7 | 3.2828 | 4.6198 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.7101 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 9.4734 | d2 | air |  |
| 3 | 4.436 | 2.88 | 1.52542 / 55.78 | asphere |
| 4 | -6.4974 | d4 | air | asphere |
| 5 | -7.9073 | 0.83 | 1.58423 / 30.49 | asphere |
| 6 | 413.4453 | d6 | air | asphere |
| 7 | infinity | 11.75 | 1.52542 / 55.78 |  |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 0.125 | air |  |
| 10 | 8.7661 | 27 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.55 | air |  |
| 12 | 11.0069 | 3.2 | 1.49241 / 57.66 | asphere |
| 13 | -78.4183 | 16.9 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.1472 | -1.7346E-03 | -3.0806E-05 | -5.8541E-06 | 2.8383E-07 |
| 4 | 0.0976 | 1.8229E-03 | -4.9836E-05 | 1.8886E-06 | 2.9337E-07 |
| 5 | 3.6416 | 3.0122E-03 | 3.9661E-04 | -7.9567E-05 | 5.9032E-06 |
| 6 | 3.5017 | 1.7615E-03 | 7.2179E-04 | -6.3774E-05 | -2.7087E-06 |
| 12 | 0 | -2.0589E-04 | 4.1192E-06 | -1.2619E-07 | 1.343E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0044 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.04 |  | 0.006 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.51 to -0.49 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.20 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
