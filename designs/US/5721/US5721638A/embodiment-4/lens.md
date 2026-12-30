# Zoom viewfinder, angular magnification 0.3 to 0.77

- lens: US5721638A/embodiment-4
- source: US5721638A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.3 to 0.77 times as large as without
it. The patent's title is "Wide-angle variable magnification viewfinder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 0.3 | 31.8 | 3.242 | 10.112 | 1 |
| 2 | not given | 15.9 | 4.465 | 2.44 | 7.447 |
| 3 | 0.77 | 11.95 | 2.5 | 0.972 | 10.898 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.04 | 1.1 | 1.492 / 57.4 |  |
| 2 | 11.111 | d2 | air | asphere |
| 3 | -100 | 1.3 | 1.492 / 57.4 | asphere |
| 4 | 8.891 | d4 | air | asphere |
| 5 | 12.384 | 1.71 | 1.73077 / 40.5 | asphere |
| 6 | -10.32 | 0.08 | air |  |
| 7 | -9.288 | 0.85 | 1.84666 / 23.8 |  |
| 8 | 76.422 | 2.31 | 1.48749 / 70.4 |  |
| 9 | -6.318 | d9 | air |  |
| 10 | infinity | 14.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.7 | air |  |
| 12 | 9.953 | 2 | 1.492 / 57.4 | asphere |
| 13 | 49.911 | 4.06 | air |  |
| 14 | infinity | 25.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.9 | air |  |
| 16 | 29.168 | 3.64 | 1.67003 / 47.2 |  |
| 17 | -7.798 | 0.92 | 1.74077 / 27.8 |  |
| 18 | -23.121 | 17.49 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.307603 | -1.940226E-04 | -4.862763E-05 | 0 | 0 |
| 3 | -110 | -1.91646E-03 | -9.219066E-06 | -2.553352E-05 | 1.840787E-06 |
| 4 | -42.95365 | 3.469372E-03 | -6.871324E-04 | 4.514409E-05 | -1.027063E-06 |
| 5 | -39.56304 | 1.503123E-03 | -1.595635E-04 | 7.511646E-06 | -1.436564E-07 |
| 12 | -100 | 2.863686E-03 | -1.916809E-04 | 6.066814E-06 | -6.78115E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.3 |  | 0.0054 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.77 |  | 0.0046 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 to 0.03 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.38 dioptres of that.
- The exponent of K of surface 2 is lost in the text. It is taken as E+01, K = 3.307603, because
  rays then come together.
- The table was read by a program and not by a person.
