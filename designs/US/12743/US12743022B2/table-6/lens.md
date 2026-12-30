# Lithography lens for the i-line, 1:1, large field, design N345a

- lens: US12743022B2/table-6
- source: US12743022B2
- example: Tables 6 and 6A, design N345a, in text.md
- type: lithography, lenses
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.18
- wavelength_um: 0.3655
- reading: AI

## Description

A lens by Carl Zeiss SMT that copies a whole mask of 104 by 132 mm at its own size with light of
365.5 nm, from the patent "Projection lens, projection exposure apparatus and projection exposure
method". Its two halves are mirror images of each other about the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 365.5 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 75.81 from surface 1.
- Stop: surface 15.
- Aperture: numerical aperture 0.18.
- Field: object heights up to 84.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -245.191 | 20.98 | 1.474477 | asphere |
| 2 | -139.596 | 27.771 | air | asphere |
| 3 | 171.276 | 42.632 | 1.474477 |  |
| 4 | 8532.088 | 87.623 | air | asphere |
| 5 | -196.785 | 6.999 | 1.474477 | asphere |
| 6 | 144.025 | 71.168 | air |  |
| 7 | 276.899 | 11.318 | 1.474477 | asphere |
| 8 | 358.279 | 41.122 | air |  |
| 9 | -102.925 | 6.998 | 1.619068 |  |
| 10 | 1685.182 | 4.768 | air |  |
| 11 | 4395.516 | 47.601 | 1.474477 | asphere |
| 12 | -168.929 | 0.998 | air |  |
| 13 | 423.713 | 53.723 | 1.474477 |  |
| 14 | -161.935 | 0.498 | air | asphere |
| 15 | infinity | 0.498 | air | aperture stop |
| 16 | 161.935 | 53.723 | 1.474477 | asphere |
| 17 | -423.713 | 0.998 | air |  |
| 18 | 168.929 | 47.601 | 1.474477 |  |
| 19 | -4395.516 | 4.768 | air | asphere |
| 20 | -1685.182 | 6.998 | 1.619068 |  |
| 21 | 102.925 | 41.122 | air |  |
| 22 | -358.279 | 11.318 | 1.474477 |  |
| 23 | -276.899 | 71.168 | air | asphere |
| 24 | -144.025 | 6.999 | 1.474477 |  |
| 25 | 196.785 | 87.623 | air | asphere |
| 26 | -8532.088 | 42.632 | 1.474477 | asphere |
| 27 | -171.276 | 27.771 | air |  |
| 28 | 139.596 | 20.98 | 1.474477 | asphere |
| 29 | 245.191 | 75.81 | air | asphere |

Materials with their indices at 365.5, 364.5 and 366.5 nm: SILUV (fused silica) 1.474477 / 1.474623
/ 1.474332; LF5 1.619068 / 1.619457 / 1.618683.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.678285E-07 | -4.180387E-11 | -3.200353E-15 | 7.607847E-19 | -3.738705E-23 | 6.471811E-28 |
| 2 | 0 | 3.168599E-07 | -3.046929E-11 | -4.385053E-15 | 9.452445E-19 | -6.704496E-23 | 1.926133E-27 |
| 4 | 0 | -1.933666E-07 | 3.098033E-11 | -4.010763E-15 | 3.681612E-19 | -1.951021E-23 | 4.511682E-28 |
| 5 | 0 | -3.602011E-07 | 4.075956E-11 | -1.397169E-15 | 1.006822E-19 | -4.108267E-23 | 3.968684E-27 |
| 7 | 0 | 1.249264E-07 | -1.419538E-11 | 8.232973E-16 | 3.296397E-20 | -1.35125E-23 | 1.789603E-27 |
| 11 | 0 | 4.486274E-08 | -1.534573E-12 | 4.347996E-16 | -4.481159E-20 | 1.473479E-24 | -3.605964E-30 |
| 14 | 0 | 4.340755E-08 | 1.330151E-12 | 3.621365E-17 | 1.688777E-21 | -8.437869E-26 | 2.740874E-30 |
| 16 | 0 | -4.340755E-08 | -1.330151E-12 | -3.621365E-17 | -1.688777E-21 | 8.437869E-26 | -2.740874E-30 |
| 19 | 0 | -4.486274E-08 | 1.534573E-12 | -4.347996E-16 | 4.481159E-20 | -1.473479E-24 | 3.605964E-30 |
| 23 | 0 | -1.249264E-07 | 1.419538E-11 | -8.232973E-16 | -3.296397E-20 | 1.35125E-23 | -1.789603E-27 |
| 25 | 0 | 3.602011E-07 | -4.075956E-11 | 1.397169E-15 | -1.006822E-19 | 4.108267E-23 | -3.968684E-27 |
| 26 | 0 | 1.933666E-07 | -3.098033E-11 | 4.010763E-15 | -3.681612E-19 | 1.951021E-23 | -4.511682E-28 |
| 28 | 0 | -3.168599E-07 | 3.046929E-11 | 4.385053E-15 | -9.452445E-19 | 6.704496E-23 | -1.926133E-27 |
| 29 | 0 | -2.678285E-07 | 4.180387E-11 | 3.200353E-15 | -7.607847E-19 | 3.738705E-23 | -6.471811E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.0001 | printed | Table 7 |
| bf | paraxial image distance from the last surface |  | 75.81 | mm | 0.03 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space, points on the axis and 42, 60 and 84 mm from it are sharp to 0.315 waves rms or
  better after focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
