# Zoom viewfinder, angular magnification 0.4 to 1.48

- lens: US6035145A/embodiment-1
- source: US6035145A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.48 times as large as without
it. The patent's title is "Real-image variable magnification view finder". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.4 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.39 | 24.6 | 1.71 | 11.28 | 0.52 |
| 2 | 1.48 | 6.1 | 6.55 | 1.19 | 5.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.019 | 2.62 | 1.49176 / 57.4 |  |
| 2 | -16.546 | d2 | air | asphere |
| 3 | -5.83 | 1.2 | 1.58547 / 29.9 | asphere |
| 4 | 9.346 | d4 | air |  |
| 5 | 9.315 | 2.89 | 1.49176 / 57.4 |  |
| 6 | -8.089 | d6 | air | asphere |
| 7 | infinity | 1.2 | 1.58547 / 29.9 |  |
| 8 | 24.452 | 18.6 | air |  |
| 9 | 13.1 | 2.2 | 1.49176 / 57.4 |  |
| 10 | infinity | 4 | air |  |
| 11 | infinity | 31.5 | 1.49176 / 57.4 |  |
| 12 | infinity | 2.5 | air |  |
| 13 | 27.965 | 2.5 | 1.49176 / 57.4 |  |
| 14 | -28.847 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.5489E-04 | -1.3878E-07 |
| 3 | -2 | 5.7568E-04 | -3.9368E-06 |
| 6 | 0 | 7.6787E-04 | 4.7222E-06 |
| 14 | 0 | 3.3713E-05 | 1.8963E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.39 |  | 0.0058 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.48 |  | 0.0059 | printed | head of the table |
| fe | focal length of surfaces 11 to 14 |  | 29.3 | mm | 0.12 | printed | printed with the table |
| fo_1 | focal length of surfaces 1 to 9 | position 1 | 11.43 | mm | 0.04572 | printed | printed with the table |
| fo_2 | focal length of surfaces 1 to 9 | position 2 | 43.17 | mm | 0.17268 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.02 to -1.01 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.12 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
