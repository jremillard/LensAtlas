# Zoom viewfinder, 6 elements

- lens: US6088156A/embodiment-9
- source: US6088156A
- example: Embodiment 9 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 25.03 to 15.02
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.47 to 0.78 times as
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

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.47 | 25.03 | 2 | 2.993 | 23.415 |
| 2 | 0.78 | 15.02 | 2 | 1.182 | 36.434 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.112 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | -87.208 | d2 | air |  |
| 3 | -3.017 | 1 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -7.221 | d4 | air |  |
| 5 | 11.781 | 4.71 | 1.49241 / 57.66 | element 3 |
| 6 | -6.717 | d6 | air | asphere |
| 7 | 16.469 | 3 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 39.5 | 1.49241 / 57.66 | element 5 |
| 10 | -60 | 1 | air |  |
| 11 | 24.248 | 2.5 | 1.49241 / 57.66 | element 6, asphere |
| 12 | -63.12 | 13.5 | air |  |
| 13 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.4368E-03 | -6.961E-04 | 1.6897E-04 |
| 6 | 0 | 7.8664E-04 | 2.6525E-06 | 3.4439E-07 |
| 11 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.47 |  | 0.006 | printed | Embodiment 9 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.78 |  | 0.009 | printed | Embodiment 9 in text.md |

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
