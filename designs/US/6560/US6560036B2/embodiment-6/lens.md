# Zoom viewfinder, angular magnification 0.75 to 1.97

- lens: US6560036B2/embodiment-6
- source: US6560036B2
- example: Embodiment 6, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.75 to 1.97 times as large as
without it. The patent's title is "Real image type view finder". Prisms are listed as plane blocks
of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5.9 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.75 | 1 | 8.22 | 4.3967 |
| 2 | not given | 5.4383 | 4.5522 | 3.6261 |
| 3 | 1.97 | 8.9952 | 3.5489 | 1.0726 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.143 | 4.4307 | 1.49241 / 57.66 |  |
| 2 | -93.857 | d2 | air | asphere |
| 3 | -45.0222 | 1 | 1.58423 / 30.49 |  |
| 4 | 7.6983 | d4 | air | asphere |
| 5 | -7.4452 | 1 | 1.58423 / 30.49 | asphere |
| 6 | -22.1783 | d6 | air |  |
| 7 | -39.5745 | 3.5608 | 1.49241 / 57.66 | asphere |
| 8 | -7.3936 | 0.5 | air | asphere |
| 9 | 13.5435 | 30.5567 | 1.52542 / 55.78 |  |
| 10 | -30.8357 | 1.8124 | air |  |
| 11 | infinity | 1.9579 | air |  |
| 12 | -966.4532 | 17.5877 | 1.52542 / 55.78 | asphere |
| 13 | -15.664 | 1.4555 | air |  |
| 14 | 26.8635 | 3.5178 | 1.52542 / 55.78 | asphere |
| 15 | -30.0042 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.5687 | 3.4692E-05 | 3.6402E-08 | -2.3523E-09 | 1.374E-11 |
| 4 | -7.0701 | 1.6823E-03 | -5.5245E-05 | 1.4212E-06 | -1.7785E-08 |
| 5 | -0.1402 | 2.1767E-04 | -2.6608E-05 | 1.7239E-06 | 2.7839E-08 |
| 7 | -3.8529 | -6.185E-04 | -3.0526E-05 | 1.5408E-06 | -2.4826E-08 |
| 8 | -1.1926 | -4.5785E-04 | -1.4255E-05 | 7.0625E-08 | -2.8914E-09 |
| 12 | 0 | 1.4482E-04 | -1.0162E-05 | 0 | 0 |
| 14 | 0 | -7.0138E-05 | 7.6184E-08 | 0 | 0 |
| 15 | 0 | -5.0608E-05 | 9.2944E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.75 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.97 |  | 0.0079 | printed | head of the table |
| f1 | focal length of surfaces 1 to 2 |  | 25.3032 | mm | 0.1 | printed | printed with the table |
| f2 | focal length of surfaces 3 to 4 |  | -11.1746 | mm | 0.045 | printed | printed with the table |
| f3 | focal length of surfaces 5 to 6 |  | -19.6759 | mm | 0.079 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.48 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.23 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
