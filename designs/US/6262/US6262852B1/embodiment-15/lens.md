# Zoom viewfinder, angular magnification 0.36 to 1.12

- lens: US6262852B1/embodiment-15
- source: US6262852B1
- example: Embodiment 15, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.36 to 1.12 times as large as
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
| 1 | 0.36 | 27.1 | 10.5133 | 0.3376 | 0.3 |
| 2 | not given | not given | 4.0844 | 2.6395 | 1.653 |
| 3 | 1.12 | 8.4 | 0.502 | 5.9102 | 4.7712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.9845 | 0.3 | 1.58423 / 30.49 |  |
| 2 | 8.6817 | d2 | air |  |
| 3 | 6.8311 | 2.73 | 1.52542 / 55.78 | asphere |
| 4 | -10.0635 | d4 | air | asphere |
| 5 | -6.6765 | 1.0871 | 1.58423 / 30.49 | asphere |
| 6 | -7.282 | d6 | air | asphere |
| 7 | infinity | 15.1948 | 1.52542 / 55.78 |  |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 0.125 | air |  |
| 10 | 8.8273 | 26.8477 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.658 | air |  |
| 12 | 10.874 | 3.2 | 1.49241 / 57.66 | asphere |
| 13 | -83.074 | 16.9 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.1414 | -6.983E-04 | -3.2229E-05 | -1.6702E-06 | -4.4457E-07 |
| 4 | 0.1303 | 6.1657E-06 | -3.5449E-05 | -5.3721E-06 | 1.8267E-08 |
| 5 | 3.5635 | 2.4848E-03 | 3.2459E-05 | -3.0859E-05 | 9.6469E-06 |
| 6 | 4.2602 | 2.4692E-03 | 7.6644E-05 | -2.8878E-05 | 9.166E-06 |
| 12 | 0 | -2.2448E-04 | 7.0161E-06 | -2.9881E-07 | 4.6223E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.0016 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.12 |  | 0.0045 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.30 to -0.29 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.37 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
