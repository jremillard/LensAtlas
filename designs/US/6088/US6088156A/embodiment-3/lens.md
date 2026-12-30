# Zoom viewfinder, 8 elements

- lens: US6088156A/embodiment-3
- source: US6088156A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.1 to 10.2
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
| 1 | 0.5 | 24.1 | 1.767 | 12.155 | 1.325 | 1.397 |
| 2 | 0.75 | 15.8 | 1.767 | 6.849 | 4.383 | 3.645 |
| 3 | 1.13 | 10.2 | 1.767 | 2.43 | 3.79 | 8.657 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.415 | 2.57 | 1.744 / 44.7 | element 1 |
| 2 | 54.848 | d2 | air |  |
| 3 | -17.458 | 1 | 1.5842 / 30.5 | element 2 |
| 4 | 10.432 | d4 | air | asphere |
| 5 | 4.972 | 2.82 | 1.4924 / 57.7 | element 3, asphere |
| 6 | -25.625 | 0.2 | air |  |
| 7 | 10.632 | 1.6 | 1.5842 / 30.5 | element 4 |
| 8 | 4.176 | d8 | air |  |
| 9 | 6.171 | 1.58 | 1.4924 / 57.7 | element 5, asphere |
| 10 | 14.483 | d10 | air |  |
| 11 | infinity | 11.5 | 1.4924 / 57.7 | element 6 |
| 12 | infinity | 1 | air | the field frame follows |
| 13 | 14.483 | 30 | 1.4924 / 57.7 | element 7 |
| 14 | infinity | 0.7 | air |  |
| 15 | 11.845 | 2.25 | 1.4924 / 57.7 | element 8, asphere |
| 16 | -82.814 | 15 | air |  |
| 17 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.2218E-04 | -1.1793E-05 | 6.0251E-07 |
| 5 | 0 | -1.117E-03 | 8.9001E-06 | -2.2201E-06 |
| 9 | 0 | -9.7256E-05 | -3.9153E-05 | 1.4898E-06 |
| 15 | 0 | -1.2848E-04 | 4.336E-07 | -8.5149E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.5 |  | 0.006 | printed | Embodiment 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.75 |  | 0.009 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.13 |  | 0.014 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  5: A6). The field is clearly sharper with them.
- The surfaces behind the first intermediate image are a prism (a block of plastic with folded light
  path) and the eyepiece. The mirrors do not appear in the table of the patent, which gives the
  light path unfolded.
- The stop is taken at the eye point, where the pupil of the eye is. The light leaves with a slight
  divergence of half a diopter.
- The patent also moves or tilts parts for a near object. These settings are not in the table here,
  which holds the positions for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
