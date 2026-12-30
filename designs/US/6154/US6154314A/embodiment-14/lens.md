# Zoom viewfinder, angular magnification 0.5 to 0.9

- lens: US6154314A/embodiment-14
- source: US6154314A
- example: Embodiment 14, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.5 to 0.9 times as large as without
it. The patent's title is "Real image mode variable magnification finder". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.5 | 24.6 | 4.543 | 0.6 |
| 2 | 0.72 | 16.4 | 2.347 | 3.463 |
| 3 | 0.9 | 12.8 | 1.287 | 5.955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.0365 | 1.0887 | 1.58423 / 30.49 |  |
| 2 | 17.6314 | d2 | air |  |
| 3 | 5.3151 | 3.5185 | 1.52542 / 55.78 | asphere |
| 4 | -9.3705 | d4 | air | asphere |
| 5 | 10.9092 | 1.7583 | 1.58423 / 30.49 | asphere |
| 6 | 9.787 | 0.9591 | air | asphere |
| 7 | infinity | 10.8399 | 1.52542 / 55.78 |  |
| 8 | infinity | 1.465 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 9.0895 | 20.1937 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.3171 | air |  |
| 12 | 14.3834 | 2.7961 | 1.49241 / 57.66 | asphere |
| 13 | -15.4463 | 16.1201 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0026 | -7.0719E-04 | 6.9491E-05 | -4.6367E-06 | 3.6033E-07 |
| 4 | 0.0224 | 1.365E-03 | 6.2164E-05 | -4.4613E-06 | 8.7558E-07 |
| 5 | -0.0095 | 1.4093E-04 | -1.6475E-04 | 3.3235E-05 | -2.3865E-06 |
| 6 | 0.137 | 5.4346E-04 | -2.0183E-04 | 4.8855E-05 | -3.5161E-06 |
| 12 | -2.4686 | -5.0973E-05 | 5.0429E-07 | 1.3346E-08 | -5.2601E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.5 |  | 0.002 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.72 |  | 0.0085 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.9 |  | 0.0036 | printed | head of the table |
| fr | focal length of surfaces 12 to 13 |  | 15.608 | mm | 0.062 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.52 to -0.49 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.43 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
