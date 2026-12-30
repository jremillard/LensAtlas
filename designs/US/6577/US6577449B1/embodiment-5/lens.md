# Zoom telescope, angular magnification 6.1 to 11.8

- lens: US6577449B1/embodiment-5
- source: US6577449B1
- example: Embodiment 5 in text.md
- type: afocal telescope
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

An afocal system with variable magnification, for binoculars: the eye looks through it and sees the
object 6.1 to 11.8 times as large as without it. It is by Pentax Corporation from the patent
"Telescopic zoom lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21, the pupil of the eye.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Half field: 4.2 degrees at the weakest magnification.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d3 | d9 | d11 | d20 |
|---|---|---|---|---|---|
| 1 | 4.2 | 5.08 | 5.95 | 1.9 | 10.3 |
| 2 | 2 | 21.15 | 2.02 | 5.83 | 8.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 4 | 1.51633 / 64.1 | element 1 |
| 2 | -38.33 | 1.5 | 1.6668 / 33 | element 2 |
| 3 | -110 | d3 | air |  |
| 4 | infinity | 40.31 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 5 | infinity | 0.82 | air |  |
| 6 | infinity | 23.53 | 1.51633 / 64.1 | plate or prism, drawn straight |
| 7 | infinity | 1 | air |  |
| 8 | 11.041 | 2.35 | 1.6968 / 55.5 | element 3 |
| 9 | 84 | d9 | air |  |
| 10 | -5.637 | 1.2 | 1.49176 / 57.4 | element 4, asphere |
| 11 | 6.742 | d11 | air |  |
| 12 | 15.478 | 2.1 | 1.58913 / 61.2 | element 5 |
| 13 | -29.702 | 6.1 | air |  |
| 14 | -37.05 | 1.2 | 1.84666 / 23.8 | element 6 |
| 15 | 12.953 | 4.9 | 1.58913 / 61.2 | element 7 |
| 16 | -9.6 | 0.3 | air |  |
| 17 | 199.5 | 2.27 | 1.58913 / 61.2 | element 8 |
| 18 | -16.75 | 0.3 | air |  |
| 19 | 16.75 | 2.22 | 1.58913 / 61.2 | element 9 |
| 20 | -77.48 | d20 | air |  |
| 21 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -1.95 | 1.301E-03 | -2.078E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 6.1 |  | 0.05 | printed | Embodiment 5 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 11.8 |  | 0.05 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 6.118, 11.788 in the positions 1 to 2; the
  light reaches the eye with -1.03 to -0.73 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints -1 diopter for the light at the eye. One wrong radius would change that by much
  more, so it checks the whole table.
- Prisms are listed as plane blocks of glass, so the light path is unfolded.
- Field: the table prints W without saying if it is half of the field. As halves, the angles give
  about 24 degrees at the eye in both positions, as in Embodiment 2; so they are read as halves.
- With the full pupil of 2 mm and the magnification 11.8 the light from the edge of the objective
  reaches the eye with about -5 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
