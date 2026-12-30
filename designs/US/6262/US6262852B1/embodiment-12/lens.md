# Zoom viewfinder, angular magnification 0.4 to 1.04

- lens: US6262852B1/embodiment-12
- source: US6262852B1
- example: Embodiment 12, in text.md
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
| 1 | 0.4 | 24.8 | 9.1965 | 1.1036 | 0.58 |
| 2 | not given | not given | 4.0546 | 3.4815 | 0.58 |
| 3 | 1.04 | 9 | 0.7781 | 7.426 | 0.58 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.2754 | 0.87 | 1.58423 / 30.49 |  |
| 2 | 9.536 | d2 | air |  |
| 3 | 6.8412 | 2.65 | 1.52542 / 55.78 | asphere |
| 4 | -7.6555 | d4 | air | asphere |
| 5 | -8.492 | 0.9 | 1.58423 / 30.49 | asphere |
| 6 | -13.896 | d6 | air | asphere |
| 7 | infinity | 17.5303 | 1.52542 / 55.78 |  |
| 8 | -8.9258 | 0 | air |  |
| 9 | infinity | 0.125 | air |  |
| 10 | infinity | 24.657 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7 | air |  |
| 12 | 40.1022 | 2.5 | 1.49241 / 57.66 | asphere |
| 13 | -12.3485 | 16.8 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.1587 | -1.2297E-03 | -4.4768E-05 | -3.4388E-06 | -6.3978E-07 |
| 4 | 0.193 | -6.4989E-05 | -3.4059E-05 | -4.7002E-06 | -2.147E-07 |
| 5 | 3.8242 | 8.1903E-03 | -5.7588E-04 | 3.6704E-05 | 8.5147E-07 |
| 6 | 4.7229 | 8.1692E-03 | -5.9533E-04 | 6.1899E-05 | -2.2431E-06 |
| 12 | 0 | -8.4654E-06 | -9.0218E-06 | 4.2559E-07 | -7.2036E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0016 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.04 |  | 0.0042 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.46 to -0.38 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
