# Zoom viewfinder, angular magnification 0.39 to 0.56

- lens: US5323264A/embodiment-4
- source: US5323264A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.39 to 0.56 times as large as
without it. The patent's title is "Real image mode variable magnification finder optical system".
Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.7 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.4 | 25.25 | 4.911 | 0.97 |
| 2 | not given | not given | 3.353 | 2.528 |
| 3 | 0.57 | 17.25 | 2.049 | 3.832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.8275 | 1 | 1.58423 / 30.49 |  |
| 2 | 8.1837 | d2 | air | asphere |
| 3 | 17.812 | 3.938 | 1.49241 / 57.66 | asphere |
| 4 | -4.6894 | d4 | air |  |
| 5 | -15.9557 | 1.12 | 1.58423 / 30.49 | asphere |
| 6 | -17.4475 | 13.23 | air |  |
| 7 | 10.3382 | 31.273 | 1.49241 / 57.66 | asphere |
| 8 | infinity | 1.19 | air |  |
| 9 | 14.07 | 4 | 1.49241 / 57.66 | asphere |
| 10 | -52.429 | 16.5 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.6401E-04 | -3.41E-04 | 8.2078E-05 |
| 3 | 0 | -2.3287E-03 | -3.6832E-04 | 7.6308E-05 |
| 5 | 0 | -9.0322E-05 | 3.5738E-05 | -1.6914E-06 |
| 7 | 0 | 9.3799E-05 | -6.2781E-07 | -1.8706E-07 |
| 9 | 0 | -1.0415E-04 | 3.7058E-07 | -1.2658E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.57 |  | 0.011 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.46 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken as for embodiments 1 and 2,
  where the light then leaves with the same convergence at every position. Here position 2 differs
  from the others by 0.5 dioptres; one of its two spaces is probably misprinted.
- The table was read by a program and not by a person.
