# Zoom viewfinder, angular magnification 0.41 to 1.46

- lens: US6362924B1/embodiment-1
- source: US6362924B1
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.41 to 1.46 times as large as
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
| 1 | 0.413 | 24.9 | 12.4992 | 1.0128 | 8.5638 |
| 2 | 0.802 | 12 | 4.4936 | 10.0444 | 7.5378 |
| 3 | 1.487 | 6.4 | 0.2436 | 0.6956 | 21.1132 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.078 | 0.8 | 1.58364 / 57.6 | asphere |
| 2 | 43.9042 | d2 | air |  |
| 3 | 15.5381 | 2.5 | 1.49023 / 57.6 |  |
| 4 | -8.2847 | d4 | air | asphere |
| 5 | 7.5501 | 4.5608 | 1.49023 / 57.6 | asphere |
| 6 | 6.4093 | d6 | air |  |
| 7 | 12.8 | 26.8 | 1.49023 / 57.6 |  |
| 8 | -8.985 | 16 | air | asphere |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.078855 | 1.4534E-04 | -1.5922E-07 | -2.8949E-11 | -3.5616E-15 |
| 4 | -0.112712 | 3.2601E-04 | 8.2009E-06 | -3.0989E-07 | 3.0648E-09 |
| 5 | -0.262877 | 7.4672E-06 | -5.3242E-07 | -7.9391E-11 | -9.302E-15 |
| 8 | -1.537412 | -1.3307E-04 | 1.5166E-06 | 1.1678E-08 | -1.3903E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.413 |  | 0.009 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.802 |  | 0.018 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.487 |  | 0.034 | printed | head of the table |
| fo_1 | focal length of surfaces 1 to 6 | position 1 | 7.4 | mm | 0.0296 | printed | table 2 |
| fo_2 | focal length of surfaces 1 to 6 | position 2 | 14.37 | mm | 0.05748 | printed | table 2 |
| fo_3 | focal length of surfaces 1 to 6 | position 3 | 26.64 | mm | 0.10656 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.95 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
