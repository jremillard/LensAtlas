# Zoom viewfinder, angular magnification 0.4 to 1.06

- lens: US6262852B1/embodiment-5
- source: US6262852B1
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.06 times as large as without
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
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.2 | 7.7567 | 1.8839 | 1.9066 |
| 2 | not given | not given | 2.943 | 3.2421 | 5.3487 |
| 3 | 1.06 | 9 | 0.7 | 0.6446 | 10.2007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.0525 | 0.74 | 1.58423 / 30.49 |  |
| 2 | 8.3727 | d2 | air | asphere |
| 3 | 7.3181 | 1.3143 | 1.49241 / 57.66 | asphere |
| 4 | 44.3998 | d4 | air |  |
| 5 | 9.8215 | 1.7093 | 1.49241 / 57.66 |  |
| 6 | -12.585 | d6 | air | asphere |
| 7 | -26.8623 | 14.4 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6 | 26.3805 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7863 | air |  |
| 12 | 12.888 | 2.221 | 1.49241 / 57.66 | asphere |
| 13 | -36.7301 | 17.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.4745 | 9.4793E-04 | 7.8368E-05 | -1.1259E-05 | 3.435E-07 |
| 3 | -0.5225 | -6.7046E-04 | 1.1542E-04 | -1.4425E-05 | 8.2692E-07 |
| 6 | -10.8965 | -2.8795E-04 | 3.1438E-05 | -4.2576E-06 | 3.26E-07 |
| 7 | 1.3058 | -4.6174E-04 | -5.4411E-05 | 9.0328E-06 | -5.2268E-07 |
| 12 | 1.0137 | -2.103E-04 | 3.1374E-06 | -1.6951E-07 | 3.0109E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0038 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.06 |  | 0.0061 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 to -0.49 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
