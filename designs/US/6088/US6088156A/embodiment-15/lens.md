# Zoom viewfinder, 6 elements

- lens: US6088156A/embodiment-15
- source: US6088156A
- example: Embodiment 15 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24.98 to 9.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.41 to 1.14 times as
large as without it. The patent, by Olympus Optical, has the title "Finder optical system". The
prism is listed as a plane block, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.41 | 24.98 | 2.67 | 5.797 | 1.72 | 15.691 |
| 2 | 1.14 | 9.51 | 7.2 | 1 | 12.596 | 10 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.774 | 2.36 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -15.357 | d2 | air |  |
| 3 | -5.524 | 1 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 9.927 | d4 | air |  |
| 5 | 7.15 | 3.2 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -7.5 | d6 | air | asphere |
| 7 | -4.252 | 2.64 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -4.855 | d8 | air |  |
| 9 | 11.392 | 39.5 | 1.49241 / 57.66 | element 5 |
| 10 | -60 | 1 | air |  |
| 11 | 24.248 | 2.5 | 1.49241 / 57.66 | element 6, asphere |
| 12 | -63.12 | 13.5 | air |  |
| 13 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.956E-04 | -2.1652E-06 | 3.4797E-08 | 0 |
| 3 | 0 | 6.9456E-04 | -1.312E-04 | -1.3245E-06 | 9.6897E-08 |
| 5 | 0 | -6.7571E-04 | 1.9544E-04 | 4.2332E-06 | -4.5168E-07 |
| 6 | 0 | 1.8463E-03 | 9.1131E-05 | 2.0782E-05 | 0 |
| 7 | 0 | -3.4662E-04 | 9.7104E-05 | -1.0623E-05 | 0 |
| 11 | 0 | -2.5603E-05 | -5.3664E-07 | 6.0045E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.41 |  | 0.006 | printed | Embodiment 15 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.14 |  | 0.014 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces behind the first intermediate image are a prism (a block of plastic with folded light
  path) and the eyepiece. The mirrors do not appear in the table of the patent, which gives the
  light path unfolded.
- The stop is taken at the eye point, where the pupil of the eye is. The light leaves with a slight
  divergence of half a diopter.
- The patent also moves or tilts parts for a near object. These settings are not in the table here,
  which holds the positions for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
