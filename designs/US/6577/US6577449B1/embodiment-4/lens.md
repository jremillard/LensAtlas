# Zoom telescope, angular magnification 5 to 10

- lens: US6577449B1/embodiment-4
- source: US6577449B1
- example: Embodiment 4 in text.md
- type: afocal telescope
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 5.1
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

## System

- Object at infinity.
- Stop: surface 19, the pupil of the eye.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Half field: 5.1 degrees at the weakest magnification.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d3 | d5 | d9 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 13.55 | 1.77 | 14 | 9.74 | 15.2 |
| 2 | 2.4 | 23.35 | 11.57 | 1.75 | 21.99 | 12.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.701 | 4 | 1.51633 / 64.1 | element 1 |
| 2 | -41.039 | 1.5 | 1.59551 / 39.2 | element 2 |
| 3 | -1053.642 | d3 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 7 | infinity | 1 | air |  |
| 8 | 13.836 | 2.55 | 1.48749 / 70.2 | element 3 |
| 9 | 41.975 | d9 | air |  |
| 10 | -105.482 | 1.2 | 1.7725 / 49.6 | element 4 |
| 11 | 17.944 | d11 | air |  |
| 12 | 74.569 | 3.5 | 1.58913 / 61.2 | element 5 |
| 13 | -24.383 | 0.3 | air |  |
| 14 | 43.52 | 1.2 | 1.78472 / 25.7 | element 6 |
| 15 | 11.261 | 6 | 1.58913 / 61.2 | element 7 |
| 16 | -24.413 | 0.3 | air |  |
| 17 | 23.178 | 3.5 | 1.6968 / 55.5 | element 8 |
| 18 | -71.053 | d18 | air |  |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 5 |  | 0.05 | printed | Embodiment 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 10 |  | 0.05 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 4.998, 10.029 in the positions 1 to 2; the
  light reaches the eye with -1.01 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The patent prints -1 diopter for the light at the eye. One wrong radius would change that by much
  more, so it checks the whole table.
- Prisms are listed as plane blocks of glass, so the light path is unfolded.
- Field: the table prints W without saying if it is half of the field. As halves, the angles give
  about 24 degrees at the eye in both positions, as in Embodiment 2; so they are read as halves.
- The table was read by an AI from the text of the patent and traced before it was taken.
