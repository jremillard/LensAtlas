# Zoom viewfinder, angular magnification 0.4 to 1.2

- lens: US5815312A/example-1
- source: US5815312A
- example: Example 1, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.2 times as large as without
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
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 26 | 13.24 | 2.26 | 1.15 |
| 2 | not given | 17.3 | 4.85 | 3.47 | 8.33 |
| 3 | 1.2 | 8.7 | 0.8 | 7.17 | 8.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.041 | 1 | 1.58423 / 30.49 | asphere |
| 2 | 16.124 | d2 | air |  |
| 3 | 8.28 | 3.86 | 1.52542 / 55.78 | asphere |
| 4 | -11.116 | d4 | air |  |
| 5 | 17.485 | 1 | 1.58423 / 30.49 | asphere |
| 6 | 7.104 | d6 | air |  |
| 7 | 14.85 | 14 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1 | air |  |
| 9 | 13.146 | 29.5 | 1.52542 / 55.78 |  |
| 10 | infinity | 1.25 | air |  |
| 11 | 14.857 | 2.2 | 1.52542 / 55.78 |  |
| 12 | -42.24 | 18.5 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.4707E-04 | -2.7623E-05 | 1.8475E-06 | -5.2885E-08 |
| 3 | 0 | -6.6779E-04 | 1.2628E-05 | -1.0052E-06 | 2.7947E-08 |
| 5 | 0 | -1.4709E-04 | -2.7763E-06 | -3.8184E-07 | 0 |
| 7 | 0 | -2.6235E-04 | 4.9323E-05 | -2.0084E-06 | 0 |
| 12 | 0 | 6.3147E-05 | 7.4991E-08 | 1.2626E-08 | -2.0455E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.2 |  | 0.055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.53 to -0.47 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.27 dioptres of that.
- The patent prints P = 1 for every aspheric surface, which is 1 + K. K is 0.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
