# Zoom viewfinder, angular magnification 0.413 to 1.359

- lens: US6362924B1/embodiment-2
- source: US6362924B1
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.85 to 7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.413 to 1.359 times as large as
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
| 1 | 0.413 | 24.85 | 13.6633 | 1.0759 | 9.9705 |
| 2 | 0.885 | 10.85 | 4.3465 | 10.2612 | 10.102 |
| 3 | 1.359 | 7 | 1.1056 | 2.9243 | 20.6798 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.6366 | 0.85 | 1.58364 / 57.6 | element 1, asphere |
| 2 | 79.9044 | d2 | air |  |
| 3 | 22.8102 | 2.55 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -8.084 | d4 | air |  |
| 5 | 6.0636 | 3.8569 | 1.49023 / 57.6 | element 3, asphere |
| 6 | 5.0458 | d6 | air |  |
| 7 | 22.015 | 28.2625 | 1.49023 / 57.6 | element 4 |
| 8 | -9.4383 | 17 | air | asphere |
| 9 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.642426 | 2.5052E-04 | -1.6542E-07 | -3.886E-11 | -4.3582E-14 |
| 3 | -2.313504 | -3.3236E-04 | 8.8114E-08 | -6.2886E-11 | -5.1066E-15 |
| 5 | -0.042991 | -1.5251E-04 | -3.6057E-07 | -1.0453E-10 | -1.5191E-14 |
| 8 | -1.52186 | -7.5011E-05 | -7.0924E-07 | 7.8646E-09 | -6.5998E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.413 |  | 0.0055 | printed | Embodiment 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.885 |  | 0.027 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.359 |  | 0.021 | printed | Embodiment 2 in text.md |
| fo_1 | focal length of surfaces 1 to 6 | position 1 | 7.84 | mm | 0.0314 | printed | Embodiment 2 in text.md |
| fo_2 | focal length of surfaces 1 to 6 | position 2 | 16.61 | mm | 0.0664 | printed | Embodiment 2 in text.md |
| fo_3 | focal length of surfaces 1 to 6 | position 3 | 25.76 | mm | 0.103 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.36 to -0.48 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
