# Real-image viewfinder with a panorama setting, embodiment 5, magnification 0.40 to 0.77

- lens: US5359377A/embodiment-5
- source: US5359377A
- example: Embodiment 5, tables 9 and 10, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 6
- object: infinity
- half_field_deg: 23.1 to 11.65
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
| 1 | 0.4 | 23.1 | 6.4133 | 3.0546 | 9.6123 | 3.4238 |
| 2 | 0.555 | 17.05 | 6.4133 | 4.103 | 5.5025 | 6.4852 |
| 3 | 0.766 | 12.45 | 6.4133 | 9.0351 | 2.7104 | 4.3452 |
| 4 | 0.48 | 20.7 | 3.806 | 6.0391 | 9.6123 | 3.4238 |
| 5 | 0.668 | 15.6 | 3.806 | 7.0876 | 5.5025 | 6.4852 |
| 6 | 0.922 | 11.65 | 3.806 | 12.0197 | 2.7104 | 4.3452 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 13.5822 | d2 | air |  |
| 3 | 9.7215 | 5 | 1.49241 / 57.66 | element 2 |
| 4 | -25.9373 | d4 | air |  |
| 5 | -11.4264 | 1 | 1.58423 / 30.49 | element 3 |
| 6 | 12.5574 | d6 | air |  |
| 7 | 17.6116 | 3.5 | 1.49241 / 57.66 | element 4 |
| 8 | -9.5224 | d8 | air |  |
| 9 | 15.3852 | 18.026 | 1.49241 / 57.66 | prism, unfolded, element 5 |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 25 | 1.49241 / 57.66 | prism, unfolded, element 6 |
| 12 | infinity | 2 | air |  |
| 13 | 17.896 | 3.4 | 1.49241 / 57.66 | element 7 |
| 14 | -22.952 | 20 | air |  |
| 15 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -9.135600E-05 | -1.348500E-06 | 2.477200E-09 |
| 4 | 0 | 3.420700E-04 | -1.253300E-06 | 1.253800E-08 |
| 6 | 0 | -2.245200E-04 | -7.278600E-06 | 2.625100E-07 |
| 8 | 0 | 2.249800E-04 | 2.518800E-07 | 6.244200E-08 |
| 14 | 0 | 7.926700E-05 | -5.704000E-07 | 6.850100E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.006 | printed | text, data of the example |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the pupil of the eye | 0.48 |  | 0.006 | printed | text, data of the example |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.4 | 1/m | 0.3 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the usual setting (wide, middle, tele), positions 4 to 6 the panorama
  setting.
- The printed magnifications at the long end are 3 to 11 percent smaller than those of the table:
  0.54 at position 2 (table: 0.555), 0.73 at position 3 (table: 0.766), 0.65 at position 5 (table:
  0.668), 0.88 at position 6 (table: 0.922). They are left out as expected values. The table is
  right: the light leaves sharp and with nearly the same convergence at all six positions, and all
  embodiments show the same difference.
- With an object at 3 m the convergence at the eye is even more constant.
- Stop: the table ends with the pupil of the eye (EP).
- The table was read by an AI from the text of the patent and traced before it was taken.
