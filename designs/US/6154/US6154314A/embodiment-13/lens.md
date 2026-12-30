# Zoom viewfinder, angular magnification 0.5 to 0.9

- lens: US6154314A/embodiment-13
- source: US6154314A
- example: Embodiment 13, in text.md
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
| 1 | 0.5 | 24.6 | 4.562 | 0.6 |
| 2 | 0.72 | 16.4 | 2.345 | 3.406 |
| 3 | 0.9 | 12.8 | 1.274 | 5.868 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.0651 | 1.0006 | 1.58423 / 30.49 |  |
| 2 | 18.2161 | d2 | air |  |
| 3 | 5.3244 | 3.3465 | 1.52542 / 55.78 | asphere |
| 4 | -9.3855 | d4 | air | asphere |
| 5 | 10.3934 | 1.6456 | 1.58423 / 30.49 | asphere |
| 6 | 9.3913 | 0.9923 | air | asphere |
| 7 | infinity | 10.7761 | 1.52542 / 55.78 |  |
| 8 | infinity | 1.5125 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 8.9577 | 20.2534 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.2903 | air |  |
| 12 | 14.24 | 2.7946 | 1.49241 / 57.66 | asphere |
| 13 | -15.6165 | 15.9201 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0052 | -6.1645E-04 | 8.746E-05 | -6.5747E-06 | 5.2712E-07 |
| 4 | 0.0212 | 1.4315E-03 | 9.0858E-05 | -9.3088E-06 | 1.3704E-06 |
| 5 | -0.0079 | -2.8448E-04 | -3.8411E-05 | 8.5221E-06 | -7.0129E-07 |
| 6 | 0.1306 | 1.2329E-04 | -1.1992E-04 | 3.4533E-05 | -2.6934E-06 |
| 12 | -2.3828 | -5.7708E-05 | 1.0196E-06 | -1.6073E-08 | -3.085E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.5 |  | 0.002 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.72 |  | 0.0089 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.9 |  | 0.0036 | printed | head of the table |
| fr | focal length of surfaces 12 to 13 |  | 15.608 | mm | 0.062 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.54 to -0.47 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.49 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
