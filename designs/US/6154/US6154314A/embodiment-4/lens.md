# Zoom viewfinder, angular magnification 0.51 to 1.2

- lens: US6154314A/embodiment-4
- source: US6154314A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.51 to 1.2 times as large as without
it. The patent's title is "Real image mode variable magnification finder". Prisms are listed as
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
| 1 | 0.51 | 25.9 | 6.6181 | 2.6907 | 2.9886 |
| 2 | 0.74 | 17.2 | 2.7485 | 2.4771 | 5.4594 |
| 3 | 1.2 | 10.4 | 0.4416 | 0.4808 | 10.0796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.4267 | 0.3942 | 1.58423 / 30.49 |  |
| 2 | 9.6426 | d2 | air | asphere |
| 3 | 6.6372 | 1.18 | 1.49241 / 57.66 | asphere |
| 4 | 10.3044 | d4 | air |  |
| 5 | 7.4029 | 2.0344 | 1.49241 / 57.66 |  |
| 6 | -12.633 | d6 | air | asphere |
| 7 | -56.6021 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.7516 | 23.9805 | 1.52542 / 55.78 |  |
| 11 | -38.864 | 0.5 | air |  |
| 12 | 15.3539 | 2.3917 | 1.52542 / 55.78 | asphere |
| 13 | -38.0404 | 17.1076 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -12.8863 | 1.3626E-03 | -3.0178E-05 | 1.0673E-06 | -2.4893E-07 |
| 3 | 1.1261 | -9.6558E-04 | 3.0563E-05 | 1.5913E-07 | -3.4994E-07 |
| 6 | -5.8989 | 5.3618E-04 | -1.6872E-05 | 7.0618E-06 | -4.5401E-07 |
| 7 | 21.4591 | -3.3823E-04 | 2.5756E-05 | -1.3747E-06 | -6.0115E-08 |
| 12 | 0.9743 | -1.6268E-04 | 4.7138E-07 | 3.1736E-08 | -1.0414E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.51 |  | 0.002 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.74 |  | 0.0071 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.2 |  | 0.0048 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.20 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The patent prints the last term of surface 2 as "A4 = 1.0673 x 10^-6". A4 is already given there
  and A8 is missing, so it is taken as A8.
- The table was read by a program and not by a person.
