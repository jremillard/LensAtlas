# Zoom viewfinder, 7 elements

- lens: US6088156A/embodiment-10
- source: US6088156A
- example: Embodiment 10 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 25.97 to 15.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.45 to 0.78 times as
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

| position | angular magnification | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.45 | 25.97 | 4.268 | 0.71 | 3.849 |
| 2 | 0.78 | 15.26 | 1.2 | 0.71 | 19.878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.947 | 8 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -7.671 | 0.03 | air |  |
| 3 | 13.455 | 6.48 | 1.49241 / 57.66 | element 2 |
| 4 | -10.069 | d4 | air | asphere |
| 5 | -9.132 | 1 | 1.58423 / 30.49 | element 3, asphere |
| 6 | 89.015 | d6 | air |  |
| 7 | -47.427 | 1 | 1.58423 / 30.49 | element 4 |
| 8 | -138.936 | d8 | air |  |
| 9 | 15.281 | 3 | 1.49241 / 57.66 | element 5 |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 39.5 | 1.49241 / 57.66 | element 6 |
| 12 | -60 | 1 | air |  |
| 13 | 24.248 | 2.5 | 1.49241 / 57.66 | element 7, asphere |
| 14 | -63.12 | 13.5 | air |  |
| 15 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.5307E-04 | -4.6956E-05 | -4.1702E-07 |
| 4 | 0 | 3.8932E-04 | -2.5376E-07 | 7.2986E-09 |
| 5 | 0 | 3.1099E-04 | 3.2293E-06 | -2.5062E-08 |
| 13 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.45 |  | 0.013 | printed | Embodiment 10 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.78 |  | 0.023 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces behind the first intermediate image are a prism (a block of plastic with folded light
  path) and the eyepiece. The mirrors do not appear in the table of the patent, which gives the
  light path unfolded.
- The stop is taken at the eye point, where the pupil of the eye is. The light leaves with a slight
  convergence of half a diopter.
- The patent also moves or tilts parts for a near object. These settings are not in the table here,
  which holds the positions for an object at infinity.
- The numbers give a magnification 2.2 % above the printed one at both positions. Left as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
