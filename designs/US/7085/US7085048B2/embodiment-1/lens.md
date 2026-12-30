# Zoom viewfinder, angular magnification 0.38 to 0.73

- lens: US7085048B2/embodiment-1
- source: US7085048B2
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 0.73 times as large as
without it. The patent's title is "Real image type variable magnification finder and imaging
apparatus using the same". Prisms are listed as plane blocks of glass, so the light path is
unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 11.
- Aperture: 4 mm diameter at the stop.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.39 | 6.616 | 0 |
| 2 | 0.54 | 3.524 | 2.404 |
| 3 | 0.73 | 1.295 | 5.647 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.4984 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 12.8856 | d2 | air |  |
| 3 | 19.3414 | 3.47 | 1.49236 / 57.86 | asphere |
| 4 | -5.0133 | d4 | air | asphere |
| 5 | infinity | 14.375 | air |  |
| 6 | infinity | 0 | air |  |
| 7 | 9.3858 | 31 | 1.52542 / 55.78 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 13.5064 | 2.1 | 1.49236 / 57.86 | asphere |
| 10 | -48.4441 | 15 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.6437E-03 | -8.3639E-05 | -9.7824E-06 | 6.7879E-08 |
| 4 | 0 | -2.6296E-04 | -6.2017E-05 | -3.6509E-06 | 2.622E-07 |
| 9 | 0 | -1.0735E-04 | 1.1374E-06 | -3.5545E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.39 |  | 0.0058 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.54 |  | 0.013 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.73 |  | 0.0057 | printed | head of the table |
| fn | focal length of surfaces 1 to 2 |  | -11.16 | mm | 0.045 | printed | printed with the table |
| fp | focal length of surfaces 3 to 4 |  | 8.49 | mm | 0.034 | printed | printed with the table |
| fe | focal length of surfaces 5 to 10 |  | 21.02 | mm | 0.084 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 1000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.10 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.32 dioptres of that.
- The table was read by a program and not by a person.
