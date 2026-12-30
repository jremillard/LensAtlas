# Real-image viewfinder with a panorama setting, embodiment 1, magnification 0.42 to 0.77

- lens: US5359377A/embodiment-1
- source: US5359377A
- example: Embodiment 1, tables 1 and 2, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 6
- object: infinity
- half_field_deg: 24.9 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus for a lens-shutter camera, from the patent "Real image type variable
magnification view-finder optical system". A small picture forms between two prisms that turn it
upright, and the eyepiece shows it to the eye. One space inside the front group changes when the
camera is switched to panorama pictures. The finder then magnifies more, so that the wide and low
picture fills the view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.42 | 24.9 | 1 | 19.8269 | 7.5305 | 2.8556 |
| 2 | 0.55 | 19.45 | 1 | 14.3983 | 10.4829 | 5.3318 |
| 3 | 0.767 | 14.2 | 1 | 9.3809 | 15.4403 | 5.3917 |
| 4 | 0.5 | 23.1 | 2.6456 | 12.6934 | 7.5305 | 2.8555 |
| 5 | 0.66 | 17.95 | 2.6456 | 7.2648 | 10.4829 | 5.3318 |
| 6 | 0.919 | 13 | 2.6456 | 2.2475 | 15.4403 | 5.3917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -134.7637 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 4.823 | d2 | air |  |
| 3 | 9.046 | 2 | 1.49241 / 57.66 | element 2 |
| 4 | 359.1474 | d4 | air |  |
| 5 | 11.7341 | 3.5 | 1.49241 / 57.66 | element 3 |
| 6 | -19.3895 | d6 | air |  |
| 7 | 41.3019 | 1 | 1.58423 / 30.49 | element 4 |
| 8 | 8.3103 | d8 | air |  |
| 9 | 7.646 | 20.445 | 1.49241 / 57.66 | prism, unfolded, element 5 |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 25 | 1.49241 / 57.66 | prism, unfolded, element 6 |
| 12 | infinity | 2 | air |  |
| 13 | 17.8899 | 3.4 | 1.49241 / 57.66 | element 7 |
| 14 | -22.9622 | 20 | air |  |
| 15 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -0.0017361 | 2.272800E-05 | -2.623900E-06 |
| 3 | 0 | -4.945900E-04 | 1.265600E-05 | -1.176300E-07 |
| 6 | 0 | 1.223700E-04 | 1.452000E-06 | 1.088400E-09 |
| 9 | 0 | -3.646300E-04 | 3.041200E-06 | -1.208500E-07 |
| 14 | 0 | 7.926700E-05 | -5.704000E-07 | 6.850100E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.42 |  | 0.006 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.55 |  | 0.006 | printed | text, data of the example |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the pupil of the eye | 0.5 |  | 0.006 | printed | text, data of the example |
| gamma_5 | angular magnification, absolute value | position 5, small angles, seen from the pupil of the eye | 0.66 |  | 0.006 | printed | text, data of the example |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.4 | 1/m | 0.3 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the usual setting (wide, middle, tele), positions 4 to 6 the panorama
  setting.
- The printed magnifications at the long end are 3 to 11 percent smaller than those of the table:
  0.73 at position 3 (table: 0.767), 0.88 at position 6 (table: 0.919). They are left out as
  expected values. The table is right: the light leaves sharp and with nearly the same convergence
  at all six positions, and all embodiments show the same difference.
- With an object at 3 m the convergence at the eye is even more constant.
- Stop: the table ends with the pupil of the eye (EP).
- The table was read by an AI from the text of the patent and traced before it was taken.
