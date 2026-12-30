# Zoom viewfinder, angular magnification 0.4 to 1.4

- lens: US5920427A/embodiment-2
- source: US5920427A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.4 times as large as without
it. The patent's title is "Keplerian variable magnification finder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.2 | 9.827 | 4.319 | 4.467 |
| 2 | 0.75 | 12.95 | 2.805 | 6.012 | 9.795 |
| 3 | 1.4 | 6.85 | 0.8 | 0.8 | 17.014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.899 | 1 | 1.58423 / 30.49 |  |
| 2 | 7.756 | d2 | air | asphere |
| 3 | 10.337 | 2 | 1.49241 / 57.66 |  |
| 4 | -43.636 | d4 | air | asphere |
| 5 | 10.203 | 2.6 | 1.49241 / 57.66 | asphere |
| 6 | -13.386 | d6 | air |  |
| 7 | -8.642 | 13 | 1.5254 / 56.25 | asphere |
| 8 | infinity | 1 | air |  |
| 9 | 13.746 | 29.5 | 1.5254 / 56.25 |  |
| 10 | infinity | 1 | air |  |
| 11 | 13.954 | 3.5 | 1.49241 / 57.66 | asphere |
| 12 | -36.629 | 17 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.0966E-04 | -7.0073E-06 | -9.6883E-08 |
| 4 | 5.8567 | 1.1218E-04 | 2.8756E-06 | 1.4969E-07 |
| 5 | 0 | -3.2893E-04 | -5.1321E-07 | -1.6715E-08 |
| 7 | 1.9537 | -1.2601E-05 | 2.8742E-05 | 0 |
| 11 | 0.2952 | 1.4628E-04 | 5.1635E-06 | 0 |
| 12 | 3.4032 | 2.7379E-04 | 6.8191E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.75 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.4 |  | 0.055 | printed | head of the table |
| f1 | focal length of surfaces 1 to 2 |  | -8.378 | mm | 0.034 | printed | printed with the table |
| f3 | focal length of surfaces 5 to 6 |  | 12.202 | mm | 0.049 | printed | printed with the table |
| fo_1 | focal length of surfaces 1 to 7 | position 1 | 8.401 | mm | 0.033604 | printed | printed with the table |
| fo_2 | focal length of surfaces 1 to 7 | position 2 | 15.715 | mm | 0.06286 | printed | printed with the table |
| fo_3 | focal length of surfaces 1 to 7 | position 3 | 29.397 | mm | 0.117588 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 to 0.01 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.15 dioptres of that.
- The table was read by a program and not by a person.
