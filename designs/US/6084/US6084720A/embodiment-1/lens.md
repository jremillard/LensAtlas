# Zoom viewfinder, angular magnification 0.43 to 1.01

- lens: US6084720A/embodiment-1
- source: US6084720A
- example: Embodiment 1, in text.md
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
| 1 | 0.432 | 25.95 | 6.8 | 2.59 | 2.46 |
| 2 | not given | not given | 3.59 | 3.25 | 5 |
| 3 | 1.014 | 10.4 | 0.85 | 0.73 | 10.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.958 | 0.7 | 1.58423 / 30.49 |  |
| 2 | 9.072 | d2 | air | asphere |
| 3 | 6.291 | 1.53 | 1.49241 / 57.66 | asphere |
| 4 | -61.633 | d4 | air |  |
| 5 | 16.055 | 1.33 | 1.49241 / 57.66 |  |
| 6 | -14.618 | d6 | air | asphere |
| 7 | -24.541 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | 12.504 | 26.5 | 1.52542 / 55.78 |  |
| 10 | -124.987 | 1.5 | air |  |
| 11 | 14.176 | 4.75 | 1.52542 / 55.78 | asphere |
| 12 | -47.882 | 18.5 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -17.4679 | 2.3937E-03 | -2.4953E-04 | 3.4063E-05 | -3.1907E-06 |
| 3 | 1.3715 | -1.3301E-03 | -2.2595E-05 | -1.4247E-06 | -2.2948E-07 |
| 6 | -5.9176 | 3.8448E-04 | 6.2037E-06 | 1.3894E-06 | -1.6737E-07 |
| 7 | 21.8505 | -6.941E-04 | 1.1885E-04 | -8.0697E-06 | 0 |
| 11 | 1.0224 | -9.1751E-05 | -3.0775E-06 | 8.4886E-08 | -1.1576E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.432 |  | 0.0044 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.014 |  | 0.0041 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.70 to -0.52 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken, the distance that fits the
  other finders of this owner. The convergence changes a little over the zoom at every distance.
- The table was read by a program and not by a person.
