# Zoom viewfinder, 6 elements

- lens: US6088156A/embodiment-4
- source: US6088156A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24.3 to 13.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene 0.417 to 0.736 times as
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
| 1 | 0.417 | 24.3 | 9.13 | 5.671 | 5.091 |
| 2 | 0.736 | 13.16 | 1.679 | 1.049 | 17.164 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.444 | 1 | 1.58362 / 30.37 | element 1, asphere |
| 2 | 128.256 | d2 | air |  |
| 3 | 7.656 | 5.22 | 1.4926 / 58.02 | element 2 |
| 4 | -13.8 | d4 | air | asphere |
| 5 | -36.59 | 1 | 1.58362 / 30.37 | element 3 |
| 6 | 71.209 | d6 | air | asphere |
| 7 | 13.636 | 2.9 | 1.4926 / 58.02 | element 4 |
| 8 | infinity | 1 | air |  |
| 9 | 33.405 | 39.5 | 1.4926 / 58.02 | element 5 |
| 10 | infinity | 1 | air |  |
| 11 | 17.509 | 2.5 | 1.4926 / 58.02 | element 6 |
| 12 | -64.396 | 13.5 | air | asphere |
| 13 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.0788E-05 | -4.0427E-05 | 6.2311E-06 |
| 4 | 0 | 6.5521E-04 | 5.8398E-06 | 1.053E-07 |
| 6 | 0 | 8.6696E-06 | -1.9119E-07 | 3.5113E-07 |
| 12 | 0 | 4.91E-05 | -1.7743E-06 | 4.2481E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.417 |  | 0.006 | printed | Embodiment 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.736 |  | 0.009 | printed | Embodiment 4 in text.md |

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
- The half field is printed with embodiment 14, which uses the same finder: same radii and spaces,
  indices 1.58423 and 1.49241. It prints surface 12 as -63.396 and gives the last asphere to
  surface 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
