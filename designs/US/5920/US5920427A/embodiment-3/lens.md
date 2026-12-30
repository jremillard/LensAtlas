# Zoom viewfinder, angular magnification 0.4 to 1.4

- lens: US5920427A/embodiment-3
- source: US5920427A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.4 times as large as without
it. The patent's title is "Keplerian variable magnification finder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.4 | 25.2 | 9.112 | 6.151 | 2.534 | 0.8 |
| 2 | 0.75 | 13.1 | 2.438 | 6.494 | 7.772 | 1.894 |
| 3 | 1.4 | 6.9 | 0.8 | 0.8 | 14.443 | 2.556 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.509 | 1 | 1.58423 / 30.49 |  |
| 2 | 7.82 | d2 | air | asphere |
| 3 | 5.553 | 2.5 | 1.49241 / 57.66 |  |
| 4 | 18.121 | d4 | air | asphere |
| 5 | 10.154 | 2.5 | 1.49241 / 57.66 | asphere |
| 6 | -12.697 | d6 | air |  |
| 7 | -13.158 | 1 | 1.58423 / 30.49 | asphere |
| 8 | -298.71 | d8 | air |  |
| 9 | infinity | 13 | 1.5254 / 56.25 |  |
| 10 | infinity | 1 | air |  |
| 11 | 11.788 | 29.5 | 1.5254 / 56.25 |  |
| 12 | infinity | 1.1 | air |  |
| 13 | 13.977 | 3 | 1.49241 / 57.66 |  |
| 14 | -36.939 | 17 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.7304E-04 | -1.5521E-05 | -4.7525E-07 |
| 4 | 0 | 1.1895E-03 | 3.8376E-05 | 1.0896E-06 |
| 5 | 0 | -3.3274E-04 | 2.955E-06 | -2.5211E-07 |
| 7 | 0.4227 | -1.6225E-04 | -6.9102E-06 | 4.2265E-07 |
| 14 | 8.8576 | 1.0586E-04 | -6.8625E-08 | 8.7465E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.75 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.4 |  | 0.055 | printed | head of the table |
| f1 | focal length of surfaces 1 to 2 |  | -8.334 | mm | 0.033 | printed | printed with the table |
| f3 | focal length of surfaces 5 to 6 |  | 11.887 | mm | 0.048 | printed | printed with the table |
| fo_1 | focal length of surfaces 1 to 8 | position 1 | 8.401 | mm | 0.033604 | printed | printed with the table |
| fo_2 | focal length of surfaces 1 to 8 | position 2 | 15.714 | mm | 0.062856 | printed | printed with the table |
| fo_3 | focal length of surfaces 1 to 8 | position 3 | 29.394 | mm | 0.117576 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 to 0.01 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- The table was read by a program and not by a person.
