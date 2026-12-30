# Zoom telescope, angular magnification 5 to 10

- lens: US6577449B1/embodiment-3
- source: US6577449B1
- example: Embodiment 3 in text.md
- type: afocal telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

An afocal system with variable magnification, for binoculars: the eye looks through it and sees the
object 5 to 10 times as large as without it. It is by Pentax Corporation from the patent "Telescopic
zoom lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19, the pupil of the eye.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Half field: 5.3 degrees at the weakest magnification.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d3 | d5 | d9 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.3 | 17.4 | 1.1 | 11.51 | 9.33 | 15.4 |
| 2 | 2.5 | 26.4 | 10.1 | 1.87 | 18.96 | 12.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.065 | 4 | 1.51633 / 64.1 | element 1 |
| 2 | -42.492 | 1.5 | 1.60342 / 38 | element 2 |
| 3 | -714.368 | d3 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 7 | infinity | 0.65 | air |  |
| 8 | 11.709 | 2.93 | 1.48749 / 70.2 | element 3 |
| 9 | 34.046 | d9 | air |  |
| 10 | -12.694 | 1.2 | 1.49176 / 57.4 | element 4, asphere |
| 11 | 18.395 | d11 | air |  |
| 12 | 116.642 | 3.5 | 1.58913 / 61.2 | element 5 |
| 13 | -19.086 | 0.3 | air |  |
| 14 | 78.105 | 1.2 | 1.78472 / 25.7 | element 6 |
| 15 | 12.713 | 7 | 1.58913 / 61.2 | element 7 |
| 16 | -20.889 | 0.3 | air |  |
| 17 | 26.526 | 3.5 | 1.6968 / 55.5 | element 8 |
| 18 | -70.511 | d18 | air |  |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -1 | 3.12E-04 | -1.654E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 5 |  | 0.05 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 10 |  | 0.05 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 4.992, 10.012 in the positions 1 to 2; the
  light reaches the eye with -1.11 to -0.93 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints -1 diopter for the light at the eye. One wrong radius would change that by much
  more, so it checks the whole table.
- Prisms are listed as plane blocks of glass, so the light path is unfolded.
- Field: the table prints W without saying if it is half of the field. As halves, the angles give
  about 25 degrees at the eye in both positions, as in Embodiment 2; so they are read as halves.
- The patent marks surface 11 as the asphere. Here the terms are at surface 10, the front of the
  same lens: in Embodiments 1, 2 and 5 the front of this lens is the asphere, and in Embodiment 2
  that surface has the number 11. Real rays agree: at half the field of position 2 the light reaches
  the eye with -0.3 diopters, but with -16 diopters if the terms are at surface 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
