# Zoom viewfinder, angular magnification 0.34 to 0.86

- lens: US5410430A/table-16
- source: US5410430A
- example: Table 16, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.86 times as large as
without it. The patent's title is "Variable power view finder". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.6 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d6 | d10 |
|---|---|---|---|---|
| 1 | 0.34 | 0.5 | 13.37 | 11.69 |
| 2 | 0.86 | 0.52 | 1.84 | 23.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -78.822 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 28.296 | 2.54 | air | asphere |
| 5 | 31.67 | 1.9 | 1.49176 / 57.4 | asphere |
| 6 | 10.116 | d6 | air | asphere |
| 7 | 10.744 | 2.17 | 1.49176 / 57.4 | asphere |
| 8 | -7.033 | 0.1 | air |  |
| 9 | -11.065 | 1 | 1.58547 / 29.9 |  |
| 10 | -24.387 | d10 | air | asphere |
| 11 | 6.392 | 2.33 | 1.49176 / 57.4 | asphere |
| 12 | 7.326 | 2.26 | air |  |
| 13 | 10.981 | 1.59 | 1.49176 / 57.4 | asphere |
| 14 | infinity | 6.8 | air |  |
| 15 | infinity | 23 | 1.49176 / 57.4 |  |
| 16 | infinity | 1.4 | air |  |
| 17 | 15.499 | 2.71 | 1.49176 / 57.4 |  |
| 18 | -25.133 | 1.7 | air | asphere |
| 19 | 13.317 | 2.21 | 1.58547 / 29.9 |  |
| 20 | 10 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.3324675E-04 | 1.8433007E-05 | -3.015789E-07 |
| 4 | 0 | 9.0455194E-04 | 7.0627924E-05 | -5.1958348E-07 |
| 5 | 0 | -2.0794531E-03 | 9.4284521E-05 | -2.136698E-06 |
| 6 | 0 | -2.2098978E-03 | 7.2579298E-05 | -1.9858908E-06 |
| 7 | 0 | -3.606719E-04 | -8.3711849E-06 | -6.4414696E-07 |
| 10 | 0 | 1.8557237E-04 | 8.0469356E-06 | -1.1070386E-06 |
| 11 | 0 | 1.175282E-04 | -1.5426801E-05 | 0 |
| 13 | 0 | -3.3307966E-03 | 1.8300226E-04 | -3.3900935E-06 |
| 18 | 0 | 8.1399525E-05 | -2.8696544E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.86 |  | 0.0055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -0.96 | 1/m | 0.11 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.05 to -0.97 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
