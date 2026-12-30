# Zoom viewfinder, 8 elements

- lens: US6088156A/embodiment-1
- source: US6088156A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 23.9 to 10.8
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
| 1 | 0.5 | 23.9 | 2.852 | 12.51 | 3.015 | 1.067 |
| 2 | 0.75 | 16.7 | 2.852 | 6.529 | 6.361 | 3.702 |
| 3 | 1.13 | 10.8 | 2.852 | 1.309 | 5.274 | 10.009 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 427.621 | 1 | 1.5842 / 30.5 | element 1 |
| 2 | 21.907 | d2 | air |  |
| 3 | -26.983 | 1 | 1.5842 / 30.5 | element 2 |
| 4 | 97.412 | d4 | air | asphere |
| 5 | 5.25 | 3.7 | 1.4924 / 57.7 | element 3, asphere |
| 6 | -25.997 | 0.2 | air |  |
| 7 | 11.548 | 2.41 | 1.5842 / 30.5 | element 4 |
| 8 | 3.9 | d8 | air |  |
| 9 | 9.536 | 1.75 | 1.4924 / 57.7 | element 5, asphere |
| 10 | 108.896 | d10 | air |  |
| 11 | infinity | 12 | 1.4924 / 57.7 | element 6 |
| 12 | -11.586 | 0.7 | air | the field frame follows |
| 13 | infinity | 29 | 1.4924 / 57.7 | element 7 |
| 14 | infinity | 0.7 | air |  |
| 15 | 17.326 | 2.3 | 1.4924 / 57.7 | element 8, asphere |
| 16 | -24.527 | 15 | air |  |
| 17 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.1783E-04 | -1.1803E-05 | 2.0704E-07 |
| 5 | 0 | -8.6055E-04 | -5.1448E-06 | -1.0653E-06 |
| 9 | 0 | 3.9471E-04 | -3.6821E-05 | 1.463E-06 |
| 15 | 0 | -1.1542E-04 | 3.4242E-06 | -6.9852E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.5 |  | 0.006 | printed | Embodiment 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.75 |  | 0.009 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.13 |  | 0.014 | printed | Embodiment 1 in text.md |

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
