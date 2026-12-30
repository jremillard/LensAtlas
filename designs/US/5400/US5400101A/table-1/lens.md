# Zoom viewfinder, angular magnification 0.37 to 0.65

- lens: US5400101A/table-1
- source: US5400101A
- example: Table 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.37 to 0.65 times as large as
without it. The patent's title is "Zooming finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.37 | 0.4 | 8.96 |
| 2 | 0.65 | 7.82 | 1.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -122.647 | 3.59 | 1.58547 / 29.9 | asphere |
| 2 | -15.693 | d2 | air | asphere |
| 3 | -10.817 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 31.563 | d4 | air | asphere |
| 5 | -14.65 | 1.4 | 1.49176 / 57.4 | asphere |
| 6 | 37.33 | 7.95 | air |  |
| 7 | infinity | 1.81 | 1.49176 / 57.4 |  |
| 8 | -10.85 | 3.19 | air | asphere |
| 9 | -5.075 | 1.7 | 1.49178 / 57.4 | asphere |
| 10 | -5.804 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6 | 6.0143895E-06 | 4.2474937E-07 | -9.5464581E-11 | 0 |
| 2 | -0.9 | 9.2910854E-05 | 2.1676244E-07 | -4.5117004E-10 | 0 |
| 3 | 1.1 | 8.3562832E-05 | 6.3223315E-05 | -1.5775165E-06 | 1.4210295E-08 |
| 4 | -2.6 | -1.5589183E-04 | 7.0304047E-05 | 1.4455214E-07 | 0 |
| 5 | 0 | 5.3537315E-04 | -7.3891597E-06 | 6.0458736E-07 | 0 |
| 8 | 0 | 1.201607E-04 | -1.4393431E-05 | 2.3119332E-07 | 0 |
| 9 | 0 | 5.9934798E-05 | -1.2368358E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.37 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.65 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 1000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.15 to -1.06 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
