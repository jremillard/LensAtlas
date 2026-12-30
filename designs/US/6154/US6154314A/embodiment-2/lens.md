# Zoom viewfinder, angular magnification 0.54 to 1.23

- lens: US6154314A/embodiment-2
- source: US6154314A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.54 to 1.23 times as large as
without it. The patent's title is "Real image mode variable magnification finder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.54 | 25.9 | 5.5728 | 3.2519 | 2.227 |
| 2 | 0.76 | 17.2 | 2.8171 | 3.3726 | 4.862 |
| 3 | 1.23 | 10.4 | 0.6097 | 0.6877 | 9.7544 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.943 | 0.6788 | 1.58423 / 30.49 |  |
| 2 | 7.9898 | d2 | air | asphere |
| 3 | 7.0023 | 1.9363 | 1.49241 / 57.66 | asphere |
| 4 | -26.3204 | d4 | air |  |
| 5 | 11.0355 | 1.7332 | 1.49241 / 57.66 |  |
| 6 | -14.7799 | d6 | air | asphere |
| 7 | -17.811 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 12.694 | 22.3073 | 1.52542 / 55.78 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | 13.947 | 2.9864 | 1.52542 / 55.78 | asphere |
| 13 | -19.8673 | 17.9203 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.2005 | 1.4709E-03 | -6.401E-05 | -1.4982E-06 | 2.3589E-07 |
| 3 | 0.8422 | -9.5843E-04 | 1.9336E-05 | -7.4622E-06 | 4.2967E-07 |
| 6 | -5.933 | 1.6247E-04 | 4.8657E-06 | -7.2456E-07 | 5.3749E-08 |
| 7 | 22.2054 | 1.9462E-06 | 4.3832E-05 | -7.2081E-06 | 5.7698E-07 |
| 12 | 1.0359 | -2.1363E-04 | 5.2949E-07 | -1.7094E-08 | 3.2416E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.54 |  | 0.0089 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.76 |  | 0.003 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.23 |  | 0.0049 | printed | head of the table |
| fr | focal length of surfaces 12 to 13 |  | 16.085 | mm | 0.064 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.13 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
