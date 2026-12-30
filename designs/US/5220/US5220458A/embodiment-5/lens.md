# Zoom viewfinder, angular magnification 0.48 to 0.88

- lens: US5220458A/embodiment-5
- source: US5220458A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.48 to 0.88 times as large as
without it. The patent's title is "Keplerian zoomfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.485 | 20.35 | 9.09 | 19.032 |
| 2 | 0.654 | not given | 4.638 | 22.326 |
| 3 | 0.883 | 10.7 | 1.325 | 26.792 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.9 | 1.2 | 1.5741 / 35.09 |  |
| 2 | 70.3776 | d2 | air |  |
| 3 | 12.6255 | 3.6 | 1.49108 / 57.57 |  |
| 4 | -11.2548 | d4 | air | asphere |
| 5 | 11.4 | 2.7 | 1.49108 / 57.57 |  |
| 6 | infinity | 25.8 | air |  |
| 7 | 19.018 | 2.3 | 1.49108 / 57.57 | asphere |
| 8 | -41.003 | 16 | air |  |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 4 | -3.65 | -1.4065E-07 | 1.7322E-08 |
| 7 | -1.46 | -5E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.485 |  | 0.0019 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.654 |  | 0.0026 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.883 |  | 0.0035 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.7 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.70 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- Field: the head of the table prints the full angles 40.7 and 21.4 degrees after "2∞", a misprint
  for 2ω.
- Aperture: h' = 2.0 in the head of the table is the radius of the pupil at the eye, as the text
  says.
- The table was read by a program and not by a person.
