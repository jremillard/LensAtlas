# Zoom viewfinder, 5 elements

- lens: US6088156A/embodiment-5
- source: US6088156A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.42 to 0.745 times as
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
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.42 | 3.714 | 17.1 |
| 2 | 0.745 | 0.95 | 27.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.474 | 1 | 1.5842 / 30.5 | element 1, asphere |
| 2 | -469.147 | d2 | air |  |
| 3 | 18.744 | 3 | 1.4924 / 57.7 | element 2 |
| 4 | -5.592 | d4 | air | asphere |
| 5 | 14.255 | 3 | 1.4924 / 57.7 | element 3 |
| 6 | infinity | 2 | air |  |
| 7 | infinity | 39.5 | 1.4924 / 57.7 | element 4 |
| 8 | -60 | 1 | air |  |
| 9 | 24.248 | 2.5 | 1.4924 / 57.7 | element 5, asphere |
| 10 | -63.12 | 13.5 | air |  |
| 11 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.3262E-04 | -7.4538E-05 | 1.2197E-05 |
| 4 | 0 | 4.5952E-04 | 6.9408E-06 | 9.4103E-07 |
| 9 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.42 |  | 0.006 | printed | Embodiment 5 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.745 |  | 0.009 | printed | Embodiment 5 in text.md |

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
