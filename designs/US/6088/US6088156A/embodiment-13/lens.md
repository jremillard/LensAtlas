# Zoom viewfinder, 7 elements

- lens: US6088156A/embodiment-13
- source: US6088156A
- example: Embodiment 13 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24.94 to 9.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.41 to 1.1 times as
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
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.41 | 24.94 | 3.943 | 12.527 | 6.581 | 20.164 |
| 2 | 1.1 | 9.58 | 3.943 | 1.5 | 1.2 | 36.572 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.765 | 3.02 | 1.58423 / 30.49 | element 1 |
| 2 | 11.271 | d2 | air | asphere |
| 3 | 44.383 | 1 | 1.58423 / 30.49 | element 2 |
| 4 | 14.631 | d4 | air | asphere |
| 5 | -6.84 | 1.01 | 1.58423 / 30.49 | element 3, asphere |
| 6 | -14.132 | d6 | air |  |
| 7 | 15.267 | 2.69 | 1.49241 / 57.66 | element 4 |
| 8 | -9.857 | d8 | air | asphere |
| 9 | 14.023 | 3 | 1.49241 / 57.66 | element 5 |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 39.5 | 1.49241 / 57.66 | element 6 |
| 12 | -60 | 1 | air |  |
| 13 | 24.248 | 2.5 | 1.49241 / 57.66 | element 7, asphere |
| 14 | -63.12 | 13.5 | air |  |
| 15 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.5543E-06 | -2.1601E-06 | 2.3038E-08 |
| 4 | 0 | 9.5543E-06 | 9.5543E-06 | -2.1601E-06 |
| 5 | 0 | 3.396E-04 | -3.8876E-05 | 4.7875E-06 |
| 8 | 0 | 4.3448E-04 | -2.839E-06 | -1.5265E-07 |
| 13 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.41 |  | 0.006 | printed | Embodiment 13 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.1 |  | 0.013 | printed | Embodiment 13 in text.md |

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
- Surfaces 2 and 4: the patent prints nearly the same aspheric terms for both, shifted by one term.
  Left as printed; the light from the axis leaves sharp with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
