# Zoom viewfinder, angular magnification 0.5 to 0.9

- lens: US6154314A/embodiment-6
- source: US6154314A
- example: Embodiment 6, in text.md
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
| 1 | 0.5 | 24.6 | 5.0306 | 0.595 |
| 2 | 0.72 | 16.4 | 2.6881 | 3.098 |
| 3 | 0.9 | 12.8 | 1.5559 | 5.2928 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.7327 | 1 | 1.58423 / 30.49 |  |
| 2 | 12.977 | d2 | air |  |
| 3 | 6.0114 | 3.3714 | 1.52542 / 55.78 | asphere |
| 4 | -7.1354 | d4 | air | asphere |
| 5 | 18.6067 | 1.1307 | 1.58423 / 30.49 | asphere |
| 6 | 13.2363 | 1.0195 | air | asphere |
| 7 | infinity | 12 | 1.52542 / 55.78 |  |
| 8 | infinity | 2.1309 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 8.9743 | 20.4021 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.2184 | air |  |
| 12 | 14.0632 | 2.7568 | 1.49241 / 57.66 | asphere |
| 13 | -15.8663 | 15.92 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0081 | -8.8949E-04 | -1.756E-05 | 8.427E-07 | 3.0843E-08 |
| 4 | 0.0206 | 9.0246E-04 | -2.4544E-05 | 1.9954E-06 | 1.1109E-08 |
| 5 | -0.003 | -3.8983E-05 | -1.5155E-04 | 3.1156E-05 | -1.8414E-06 |
| 6 | 0.1229 | 4.0291E-04 | -1.848E-04 | 4.6486E-05 | -2.8042E-06 |
| 12 | -2.0399 | -4.3814E-05 | -1.282E-06 | 8.9292E-08 | -1.7535E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.5 |  | 0.002 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.72 |  | 0.0088 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.9 |  | 0.0036 | printed | head of the table |
| fr | focal length of surfaces 12 to 13 |  | 15.615 | mm | 0.062 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.54 to -0.46 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.22 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
