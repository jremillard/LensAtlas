# Zoom viewfinder, angular magnification 0.414 to 1.489

- lens: US6362924B1/embodiment-3
- source: US6362924B1
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.25 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.414 to 1.489 times as large as
without it. The patent's title is "Real-image-type zoom finder". Prisms are listed as plane blocks
of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.4 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.414 | 25.25 | 12.2714 | 0.9495 | 9.0414 |
| 2 | 0.804 | 12.55 | 4.5453 | 11.2402 | 6.4768 |
| 3 | 1.489 | 6.3 | 0.5096 | 0.6521 | 21.1003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.8883 | 0.75 | 1.58364 / 57.6 | element 1 |
| 2 | 32.5607 | d2 | air | asphere |
| 3 | 13.5074 | 2.3438 | 1.49023 / 57.6 | element 2 |
| 4 | -7.8656 | d4 | air | asphere |
| 5 | 5.4561 | 2.8121 | 1.49023 / 57.6 | element 3, asphere |
| 6 | 4.6588 | d6 | air |  |
| 7 | 28.125 | 24.8438 | 1.49023 / 57.6 | element 4 |
| 8 | -8.2804 | 15 | air | asphere |
| 9 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -40.32528 | 2.2085E-04 | -3.3266E-06 | -2.0138E-06 | 1.0268E-07 |
| 4 | -0.58046 | 2.2526E-04 | -9.5613E-06 | 1.7429E-06 | -5.5168E-08 |
| 5 | -0.4614 | 3.5151E-04 | -2.7913E-06 | 2.3182E-07 | 5.5973E-09 |
| 8 | -1.562595 | -5.6471E-05 | -1.5538E-06 | 1.8914E-08 | -2.0358E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.414 |  | 0.01 | printed | Embodiment 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.804 |  | 0.02 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.489 |  | 0.035 | printed | Embodiment 3 in text.md |
| fo_1 | focal length of surfaces 1 to 6 | position 1 | 6.84 | mm | 0.03 | printed | Embodiment 3 in text.md |
| fo_2 | focal length of surfaces 1 to 6 | position 2 | 13.28 | mm | 0.0531 | printed | Embodiment 3 in text.md |
| fo_3 | focal length of surfaces 1 to 6 | position 3 | 24.62 | mm | 0.0985 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.04 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.12 dioptres of that.
- One misprint of the patent text is corrected here: the constant K of surface 2 is -39.32528, the
  patent text has 39.32528 (K here is that number minus 1). With the printed sign the light leaves
  with an error of up to 3.5 dioptres at the edge of a pupil of 2 mm, with the other sign 0.1.
- The table was read by an AI from the text of the patent and traced before it was taken.
