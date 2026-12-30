# Real-image viewfinder with a panorama setting, embodiment 4, magnification 0.42 to 0.77

- lens: US5359377A/embodiment-4
- source: US5359377A
- example: Embodiment 4, tables 7 and 8, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 6
- object: infinity
- half_field_deg: 22.7 to 11.1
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
- Stop: surface 13, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.42 | 22.7 | 1 | 11.789 | 5.8928 |
| 2 | 0.55 | 17.15 | 1 | 7.603 | 9.5264 |
| 3 | 0.766 | 12.15 | 1 | 4.0313 | 15.215 |
| 4 | 0.5 | 20.25 | 2.1672 | 9.9007 | 5.8928 |
| 5 | 0.66 | 15.45 | 2.1672 | 5.725 | 9.5264 |
| 6 | 0.917 | 11.1 | 2.1672 | 2.1449 | 15.215 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.9539 | 3 | 1.49241 / 57.66 | element 1 |
| 2 | -8.509 | d2 | air |  |
| 3 | -8.8396 | 1 | 1.58423 / 30.49 | element 2 |
| 4 | 10.9966 | d4 | air |  |
| 5 | 12.331 | 3.5 | 1.49241 / 57.66 | element 3 |
| 6 | -13.9658 | d6 | air |  |
| 7 | 11.3161 | 15.089 | 1.49241 / 57.66 | prism, unfolded, element 4 |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 25 | 1.49241 / 57.66 | prism, unfolded, element 5 |
| 10 | infinity | 2 | air |  |
| 11 | 17.896 | 3.4 | 1.49241 / 57.66 | element 6 |
| 12 | -22.952 | 20 | air |  |
| 13 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 8.153200E-04 | -7.731600E-06 | 9.812700E-08 |
| 4 | 0 | -6.542000E-04 | -1.224600E-04 | 6.535600E-06 |
| 6 | 0 | 1.803900E-04 | 5.165200E-06 | -8.505400E-08 |
| 7 | 0 | -1.360900E-04 | 4.975000E-06 | -1.011900E-07 |
| 12 | 0 | 7.926700E-05 | -5.704000E-07 | 6.850100E-09 |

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
  0.73 at position 3 (table: 0.766), 0.88 at position 6 (table: 0.917). They are left out as
  expected values. The table is right: the light leaves sharp and with nearly the same convergence
  at all six positions, and all embodiments show the same difference.
- With an object at 3 m the convergence at the eye is even more constant.
- Stop: the table ends with the pupil of the eye (EP).
- The table was read by an AI from the text of the patent and traced before it was taken.
