# Zoom viewfinder, angular magnification 0.43 to 1.01

- lens: US6084720A/embodiment-4
- source: US6084720A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1.01 times as large as
without it. The patent's title is "Small-sized real image mode zoom finder". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.432 | 25.55 | 8.54 | 1.82 | 2.04 |
| 2 | not given | not given | 4.63 | 3.97 | 3.8 |
| 3 | 1.009 | 10.3 | 0.8 | 2.27 | 9.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.916 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 11.127 | d2 | air | asphere |
| 3 | 7.395 | 1.7 | 1.52542 / 55.78 | asphere |
| 4 | -30.988 | d4 | air |  |
| 5 | 21.281 | 1.3 | 1.49241 / 57.66 |  |
| 6 | -26.915 | d6 | air | asphere |
| 7 | -52.368 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | 12.504 | 26.69 | 1.52542 / 55.78 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 14.795 | 2.45 | 1.52542 / 55.78 | asphere |
| 12 | -32.07 | 18.5 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -10.085 | 3.3985E-04 | 1.0964E-05 | 2.9651E-06 | -4.0317E-07 |
| 3 | 2.0347 | -1.2911E-03 | 7.1069E-06 | 4.9448E-07 | -3.7711E-07 |
| 6 | -5.0721 | 3.0467E-04 | 1.0782E-05 | 8.2483E-07 | -2.1377E-07 |
| 7 | -43.9144 | -5.8891E-04 | 3.9137E-05 | -1.6541E-06 | 0 |
| 11 | 0.7176 | -9.4274E-05 | -2.1222E-06 | 6.1948E-08 | -8.5431E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.432 |  | 0.0041 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.009 |  | 0.004 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.60 to -0.39 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.13 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken, the distance that fits the
  other finders of this owner. The convergence changes a little over the zoom at every distance.
- The table was read by a program and not by a person.
