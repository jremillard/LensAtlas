# Zoom viewfinder, angular magnification 0.52 to 0.96

- lens: US5220458A/embodiment-4
- source: US5220458A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.52 to 0.96 times as large as
without it. The patent's title is "Keplerian zoomfinder optical system". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.522 | 23.3 | 9.951 | 18.79 |
| 2 | 0.708 | not given | 5.09 | 22.357 |
| 3 | 0.963 | 11.85 | 1.482 | 27.242 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.5816 | 1.3 | 1.5741 / 35.09 |  |
| 2 | 82.1266 | d2 | air |  |
| 3 | 13.7483 | 3.3 | 1.49108 / 57.57 |  |
| 4 | -11.9613 | d4 | air | asphere |
| 5 | 12.102 | 2.9 | 1.49108 / 57.57 |  |
| 6 | infinity | 1.5 | air |  |
| 7 | infinity | 17.4 | 1.49108 / 57.57 |  |
| 8 | infinity | 11.6 | air |  |
| 9 | 20.47 | 3 | 1.49108 / 57.57 | asphere |
| 10 | -29.009 | 15 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 4 | -3.41 | -5.4379E-08 | 6.5121E-09 |
| 9 | -2.3 | -6E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.522 |  | 0.0021 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.708 |  | 0.0028 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.963 |  | 0.0039 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- Aperture: h' = 2.0 in the head of the table is the radius of the pupil at the eye, as the text
  says.
- The table was read by a program and not by a person.
