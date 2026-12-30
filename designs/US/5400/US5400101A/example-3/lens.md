# Zoom viewfinder, angular magnification 0.38 to 0.65

- lens: US5400101A/example-3
- source: US5400101A
- example: Example 3, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 0.65 times as large as
without it. The patent's title is "Zooming finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.38 | 0.44 | 10.46 |
| 2 | 0.65 | 6.63 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.985 | 3.59 | 1.58547 / 29.9 | asphere |
| 2 | -13.67 | d2 | air | asphere |
| 3 | -9.74 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 44.776 | d4 | air | asphere |
| 5 | -12.756 | 1.4 | 1.49176 / 57.4 | asphere |
| 6 | 39.459 | 8.01 | air |  |
| 7 | infinity | 1.89 | 1.49176 / 57.4 |  |
| 8 | -9.184 | 1.8 | air | asphere |
| 9 | -9.064 | 1.4 | 1.58547 / 29.9 | asphere |
| 10 | -11.422 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.3641677E-06 | 4.0271792E-07 | 0 | 0 |
| 2 | 0 | 1.4606938E-04 | 4.0191428E-07 | 0 | 0 |
| 3 | 0.6 | 2.6602907E-04 | 5.5822703E-05 | -1.4261182E-06 | 1.2687116E-08 |
| 4 | 0 | 7.6993401E-05 | 5.9012148E-05 | 0 | 0 |
| 5 | 0 | 4.0851955E-04 | 1.2882032E-05 | 0 | 0 |
| 8 | -0.6 | 3.230734E-04 | 0 | 0 | 0 |
| 9 | 0 | 5.5251934E-04 | 0 | 0 | 0 |
| 10 | 0 | 1.8755176E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.38 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.65 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position. They are -1.0 at both positions.
- The table was read by a program and not by a person.
