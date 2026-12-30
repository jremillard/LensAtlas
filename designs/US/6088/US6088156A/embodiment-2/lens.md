# Zoom viewfinder, 8 elements

- lens: US6088156A/embodiment-2
- source: US6088156A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 23.2 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.5 to 1.13 times as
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
- Stop: surface 17.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 0.5 | 23.2 | 1.064 | 8.562 | 5.573 | 1.322 |
| 2 | 0.75 | 16.3 | 1.064 | 4.294 | 5.093 | 6.07 |
| 3 | 1.13 | 10.5 | 1.064 | 1.864 | 1.469 | 12.124 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.378 | 1 | 1.7495 / 35.3 | element 1 |
| 2 | 35.174 | d2 | air |  |
| 3 | 18.279 | 1 | 1.5842 / 30.5 | element 2 |
| 4 | 6.306 | d4 | air | asphere |
| 5 | 3.965 | 2.15 | 1.4924 / 57.7 | element 3, asphere |
| 6 | 9.637 | 0.2 | air |  |
| 7 | 4.404 | 1.69 | 1.5842 / 30.5 | element 4 |
| 8 | 3.215 | d8 | air |  |
| 9 | 6.095 | 1.67 | 1.4924 / 57.7 | element 5, asphere |
| 10 | 20.06 | d10 | air |  |
| 11 | infinity | 12 | 1.4924 / 57.7 | element 6 |
| 12 | -10 | 0.7 | air | the field frame follows |
| 13 | infinity | 29 | 1.4924 / 57.7 | element 7 |
| 14 | infinity | 0.7 | air |  |
| 15 | 17.326 | 2.3 | 1.4924 / 57.7 | element 8, asphere |
| 16 | -24.527 | 15 | air |  |
| 17 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.7276E-04 | -6.4862E-05 | 1.9591E-06 |
| 5 | 0 | -1.6325E-03 | -2.7338E-05 | -6.8383E-06 |
| 9 | 0 | -6.9155E-04 | -3.1109E-05 | 6.9023E-07 |
| 15 | 0 | -1.1542E-04 | 3.4242E-06 | -6.9852E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.5 |  | 0.006 | printed | Embodiment 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.75 |  | 0.009 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.13 |  | 0.014 | printed | Embodiment 2 in text.md |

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
- The text prints "<24.527" for the radius of surface 16. Taken as -24.527, as in embodiment 1,
  which has the same eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
