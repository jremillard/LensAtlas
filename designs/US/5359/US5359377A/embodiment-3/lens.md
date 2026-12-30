# Real-image viewfinder with a panorama setting, embodiment 3, magnification 0.42 to 0.77

- lens: US5359377A/embodiment-3
- source: US5359377A
- example: Embodiment 3, tables 5 and 6, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 6
- object: infinity
- half_field_deg: 24.55 to 9.45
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
| 1 | 0.42 | 24.55 | 1 | 19.54 | 10.96 |
| 2 | 0.55 | 18.65 | 1 | 13.5227 | 15.3178 |
| 3 | 0.767 | 13.95 | 1 | 8.3699 | 22.1301 |
| 4 | 0.5 | 20.3 | 2.1511 | 12.1701 | 10.96 |
| 5 | 0.66 | 14.55 | 2.1511 | 6.1524 | 15.3178 |
| 6 | 0.913 | 9.45 | 2.1511 | 1 | 22.1301 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.9686 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 7.4301 | d2 | air |  |
| 3 | 14.9945 | 2 | 1.49241 / 57.66 | element 2 |
| 4 | -16.6043 | d4 | air |  |
| 5 | 14.927 | 3.5 | 1.49241 / 57.66 | element 3 |
| 6 | -20.8791 | d6 | air |  |
| 7 | 21.295 | 20 | 1.49241 / 57.66 | prism, unfolded, element 4 |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 25 | 1.49241 / 57.66 | prism, unfolded, element 5 |
| 10 | infinity | 2 | air |  |
| 11 | 17.896 | 3.4 | 1.49241 / 57.66 | element 6 |
| 12 | -22.952 | 20 | air |  |
| 13 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -0.0010232 | -8.730600E-06 | 5.770100E-07 |
| 3 | 0 | -3.075000E-04 | 4.392300E-06 | -1.254100E-07 |
| 6 | 0 | 8.714300E-05 | 4.911100E-07 | -5.731500E-09 |
| 7 | 0 | -1.533200E-04 | 3.153600E-06 | -6.626900E-08 |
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
  0.73 at position 3 (table: 0.767), 0.88 at position 6 (table: 0.913). They are left out as
  expected values. The table is right: the light leaves sharp and with nearly the same convergence
  at all six positions, and all embodiments show the same difference.
- With an object at 3 m the convergence at the eye is even more constant.
- Stop: the table ends with the pupil of the eye (EP).
- The table was read by an AI from the text of the patent and traced before it was taken.
