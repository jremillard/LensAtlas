# Zoom viewfinder, angular magnification 0.4 to 1.04

- lens: US6262852B1/embodiment-7
- source: US6262852B1
- example: Embodiment 7, in text.md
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
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 24.8 | 6.4953 | 1.9166 | 1.3405 |
| 2 | not given | not given | 2.753 | 2.7838 | 4.1852 |
| 3 | 1.04 | 9.1 | 0.7 | 0.7 | 8.3457 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.6732 | 0.7 | 1.58423 / 30.49 |  |
| 2 | 6.7495 | d2 | air | asphere |
| 3 | 5.2732 | 1.251 | 1.49241 / 57.66 | asphere |
| 4 | 56.4043 | d4 | air |  |
| 5 | 9.7835 | 1.6034 | 1.49241 / 57.66 |  |
| 6 | -11.4742 | d6 | air | asphere |
| 7 | -12.276 | 14.15 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 9.3752 | 27 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.6211 | air |  |
| 12 | 10.7196 | 2.5335 | 1.49241 / 57.66 | asphere |
| 13 | -93.6061 | 16.9 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -9.0375 | 2.919E-03 | -1.9028E-04 | 2.4857E-05 | -3.5462E-06 |
| 3 | -0.378 | -6.9458E-04 | 1.5259E-05 | 2.6078E-06 | -7.7165E-07 |
| 6 | -9.3792 | 1.3385E-04 | 2.8367E-05 | -1.5231E-06 | 7.4239E-08 |
| 7 | 17.4105 | 9.736E-04 | -3.1247E-04 | 1.2173E-04 | -1.1815E-05 |
| 12 | 2.1491 | -3.7353E-04 | -4.215E-06 | -1.7729E-08 | -5.0117E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0037 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.04 |  | 0.0054 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
