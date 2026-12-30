# Zoom viewfinder, angular magnification 0.33 to 0.9

- lens: US5917650A/embodiment-1
- source: US5917650A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 32.62 to 11.86
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.33 to 0.9 times as large as without it. The patent's title is "Variable magnification finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d7 |
|---|---|---|---|---|---|
| 1 | 0.33 | 32.62 | 3.3 | 15.109 | 15.255 |
| 2 | 0.596 | 15.9 | 6.864 | 4.318 | 22.482 |
| 3 | 0.9 | 11.86 | 2.761 | 2.224 | 28.679 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.499 | 1.5 | 1.492 / 57.4 | element 1 |
| 2 | 12.026 | d2 | air | asphere |
| 3 | 11.632 | 1.84 | 1.492 / 57.4 | element 2, asphere |
| 4 | 6.53 | d4 | air | asphere |
| 5 | 15.4 | 0.9 | 1.587 / 31 | element 3, asphere |
| 6 | 9 | 5.1 | 1.492 / 57.4 | element 4 |
| 7 | -8.42 | d7 | air |  |
| 8 | 20.48 | 4.9 | 1.492 / 57.4 | element 5 |
| 9 | infinity | 4.8 | air |  |
| 10 | infinity | 25.1 | 1.492 / 57.4 | element 6 |
| 11 | infinity | 1.4 | air |  |
| 12 | 26.432 | 2.13 | 1.492 / 57.4 | element 7, asphere |
| 13 | -20.524 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.619777 | 1.906919E-04 | -5.301008E-05 | 8.57808E-07 | -3.97E-09 |
| 3 | 4.992116 | -2.318559E-03 | -8.585752E-05 | 2.912928E-06 | -1.581E-07 |
| 4 | -7.84158 | -4.786413E-04 | -3.573633E-07 | -6.426686E-07 | 5.594403E-08 |
| 5 | -32.8035 | 3.037277E-04 | -1.407511E-05 | 1.409382E-07 | 1.230796E-09 |
| 12 | -0.7 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 17.48 mm behind the last surface | 0.33 |  | 0.0066 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 17.48 mm behind the last surface | 0.9 |  | 0.018 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table is taken as the distance to the pupil of the eye.
- Damaged numbers in the text of the aspheric table: K of surface 3 "0.4992116E" and K of surface 4
  "-0.784158E" have lost their exponents. With 4.992116 and -7.84158 the pencils from the eye stay
  sharp over the whole field at all three positions; with any other power of ten the error is 2 to
  30 dioptres. A4 of surface 4 is printed "E-13", read as E-3; A8 of surface 3 "291292BE-5" is read
  as 2912928E-5.
- The light leaves with -0.1, -0.1, -0.1 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
