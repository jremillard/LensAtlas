# Real-image viewfinder with a panorama setting, embodiment 2, magnification 0.42 to 0.77

- lens: US5359377A/embodiment-2
- source: US5359377A
- example: Embodiment 2, tables 3 and 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 6
- object: infinity
- half_field_deg: 24.35 to 11.65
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
| 1 | 0.42 | 24.35 | 1 | 22.2947 | 1 | 3.2053 |
| 2 | 0.55 | 18.15 | 1 | 16.2874 | 8.2126 | 2 |
| 3 | 0.767 | 12.95 | 1 | 9.5672 | 14.3385 | 2.5943 |
| 4 | 0.5 | 21.9 | 2.1336 | 13.7275 | 1 | 3.2053 |
| 5 | 0.66 | 16.4 | 2.1336 | 7.7202 | 8.2126 | 2 |
| 6 | 0.918 | 11.65 | 2.1336 | 1 | 14.3385 | 2.5943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.5915 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 8.7806 | d2 | air |  |
| 3 | 16.5152 | 2 | 1.49241 / 57.66 | element 2 |
| 4 | -16.6476 | d4 | air |  |
| 5 | 15.4967 | 3.5 | 1.49241 / 57.66 | element 3 |
| 6 | -27.6468 | d6 | air |  |
| 7 | -39.815 | 3 | 1.49241 / 57.66 | element 4 |
| 8 | -14.1016 | d8 | air |  |
| 9 | infinity | 23.107 | 1.49241 / 57.66 | prism, unfolded, element 5 |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 25 | 1.49241 / 57.66 | prism, unfolded, element 6 |
| 12 | infinity | 2 | air |  |
| 13 | 17.896 | 3.4 | 1.49241 / 57.66 | element 7 |
| 14 | -22.952 | 20 | air |  |
| 15 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.127100E-04 | -6.971900E-06 | 3.340800E-07 |
| 3 | 0 | -2.434300E-04 | 3.251800E-06 | -9.026000E-08 |
| 6 | 0 | 8.255700E-05 | 8.690300E-07 | -2.263900E-08 |
| 8 | 0 | 1.346100E-04 | -1.862000E-06 | 3.655100E-08 |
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
  0.73 at position 3 (table: 0.767), 0.83 at position 6 (table: 0.918). They are left out as
  expected values. The table is right: the light leaves sharp and with nearly the same convergence
  at all six positions, and all embodiments show the same difference.
- With an object at 3 m the convergence at the eye is even more constant.
- Stop: the table ends with the pupil of the eye (EP).
- The table was read by an AI from the text of the patent and traced before it was taken.
