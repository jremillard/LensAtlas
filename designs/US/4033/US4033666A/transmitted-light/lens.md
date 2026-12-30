# US4033666A: zoom illuminator for transmitted light

- lens: US4033666A/transmitted-light
- source: US4033666A
- example: Table II with the collector of Table IV, in text.md
- type: microscope illuminator
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A collector of three lenses (two aspheric surfaces) and two movable plano-convex lenses fill the
field iris and the back opening of the microscope condenser with light. Moving the pair of lenses
adapts the light to objectives from 4x to 100x. Two fixed lens groups behind the iris throw the
picture of the lamp filament onto the back opening of the condenser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Numerical aperture at the object 0.5. The patent does not print one.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | S3 | S5 |
|---|---|---|
| 1 | 10.55 | 56.25 |
| 2 | 25.55 | 41.25 |
| 3 | 49.55 | 17.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.523 / 58.60 |  |
| 2 | -9.173 | 0.1 | air |  |
| 3 | infinity | 5.5 | 1.523 / 58.60 |  |
| 4 | -11.185 | 0.1 | air | asphere |
| 5 | 15.612 | 5.5 | 1.523 / 58.60 | asphere |
| 6 | -123.354 | S3 | air |  |
| 7 | 13.48 | 4 | 1.523 / 58.60 |  |
| 8 | infinity | 7 | air |  |
| 9 | infinity | 4 | 1.523 / 58.60 |  |
| 10 | -16 | S5 | air |  |
| 11 | infinity | 10 | air | field iris |
| 12 | 105.05 | 7.5 | 1.786 / 25.52 |  |
| 13 | 38.25 | 20 | 1.588 / 61.19 |  |
| 14 | -48.5 | 52 | air |  |
| 15 | 49.75 | 12 | 1.498 / 66.94 |  |
| 16 | -240.07 | 65 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.99341 | -5.0246E-05 | -4.3451E-06 | 1.1169E-07 | -5.745E-10 |
| 5 | -0.9817 | -5.9858E-05 | -4.4852E-06 | 1.0981E-07 | -6.0834E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the filament image behind surface 17 | position 1 (4x objective) | 65 | mm | 3 | printed | table, S8 |
| image_2 | distance of the filament image behind surface 17 | position 2 (10x objective) | 65 | mm | 3 | printed | table, S8 |
| magnification_collector | magnification of the collector, surfaces 1 to 6 | filament 5 mm in front of surface 1 | 3 |  | 0.03 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is for 4x, 2 for 10x and 3 for 100x objectives. In position 3 the filament is not
  imaged at the condenser: the paraxial image is 230 mm in front of the last surface. The patent
  says nothing about this.
- This is the version with the second collector (FIG. 3, Table IV). The first collector (Table II,
  surface R4 aspheric) is left out: with it the filament image is 4 mm off in the 4x position and 28
  mm off in the 10x position, and the collector magnifies 2.4 times instead of the printed 3 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
