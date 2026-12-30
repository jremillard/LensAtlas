# Zoom viewfinder, angular magnification 0.43 to 1

- lens: US6256144B1/embodiment-2
- source: US6256144B1
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1 times as large as without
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
- Stop: surface 12.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.43 | 25.6 | 3.232 | 5.729 | 0.8 |
| 2 | 0.64 | 16.7 | 3.555 | 2.449 | 3.757 |
| 3 | 1 | 10.4 | 1.069 | 0.8 | 7.893 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.52 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 15.062 | d2 | air | asphere |
| 3 | -6.164 | 1.041 | 1.58423 / 30.49 | asphere |
| 4 | -18.904 | d4 | air |  |
| 5 | 9.585 | 2.097 | 1.52542 / 55.78 | asphere |
| 6 | -6.269 | d6 | air | asphere |
| 7 | -27.823 | 23.9 | 1.52542 / 55.78 |  |
| 8 | -17.083 | 0 | air |  |
| 9 | infinity | 18 | air |  |
| 10 | 217.193 | 2.6 | 1.49241 / 57.66 |  |
| 11 | -10.197 | 18.5 | air | asphere |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.64061 | -3.00125E-04 | -5.16751E-05 | 2.18066E-06 | 0 |
| 3 | -1.2125 | -6.73166E-04 | -2.42596E-05 | -1.39647E-05 | 9.10282E-07 |
| 5 | -9.47791 | 4.12329E-04 | -5.34777E-05 | 2.91441E-06 | -6.22966E-08 |
| 6 | -0.07796 | 4.64493E-04 | -1.576E-05 | 6.72748E-07 | 0 |
| 11 | -1.66633 | -8.32536E-05 | 1.55257E-06 | -4.3208E-08 | 3.99884E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.43 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.64 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.63 to -0.42 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.23 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken as for embodiment 1, where the
  light then leaves with the same convergence at every position. Here position 3 differs by 0.2
  dioptres.
- The table was read by a program and not by a person.
