# Zoom viewfinder, angular magnification 0.32 to 0.85

- lens: US5721638A/embodiment-3
- source: US5721638A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.32 to 0.85 times as large as
without it. The patent's title is "Wide-angle variable magnification viewfinder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 0.32 | 31.8 | 3.493 | 9.698 | 1 |
| 2 | not given | 15.9 | 4.028 | 2.144 | 8.012 |
| 3 | 0.85 | 11.95 | 1.775 | 0.973 | 11.45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.151 | 1.1 | 1.492 / 57.4 |  |
| 2 | 8.377 | d2 | air | asphere |
| 3 | -28.228 | 1.3 | 1.492 / 57.4 | asphere |
| 4 | 13.656 | d4 | air | asphere |
| 5 | 13.062 | 1.77 | 1.73077 / 40.5 | asphere |
| 6 | -10.883 | 0.1 | air |  |
| 7 | -12.446 | 0.85 | 1.84666 / 23.8 |  |
| 8 | 27.906 | 2.39 | 1.48749 / 70.4 |  |
| 9 | -7.043 | d9 | air |  |
| 10 | infinity | 14.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.7 | air |  |
| 12 | 8.096 | 2 | 1.492 / 57.4 | asphere |
| 13 | 26.621 | 3.06 | air |  |
| 14 | infinity | 23.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.85 | air |  |
| 16 | 26.415 | 3.3 | 1.67003 / 47.2 |  |
| 17 | -7.062 | 0.83 | 1.74077 / 27.8 |  |
| 18 | -20.939 | 15.84 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.252602 | -2.814715E-04 | -5.939593E-05 | 0 | 0 |
| 3 | -75.32519 | -2.055144E-03 | -2.39654E-04 | 1.182074E-05 | -2.041804E-07 |
| 4 | -110.5365 | 1.990969E-03 | -5.777878E-04 | 4.361359E-05 | -1.182438E-06 |
| 5 | -49.41326 | 1.682265E-03 | -1.810961E-04 | 9.707358E-06 | -2.196872E-07 |
| 12 | -989.9499 | 5.217551E-03 | -4.040185E-04 | 1.783187E-05 | -3.293973E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.32 |  | 0.0026 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.85 |  | 0.0047 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.01 to 0.03 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.27 dioptres of that.
- The exponent of K of surface 2 is lost in the text. It is taken as E+01, K = 1.252602, because
  rays then come together.
- The table was read by a program and not by a person.
