# Zoom telescope, angular magnification 5 to 10

- lens: US6577449B1/table-2
- source: US6577449B1
- example: Table 2, in text.md
- type: afocal telescope
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system with variable magnification: the eye looks through it and sees the object 5 to 10
times as large as without it. The patent's title is "Telescopic zoom lens system". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 30 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d3 | d10 | d12 |
|---|---|---|---|---|
| 1 | 5 | 22.71 | 11.17 | 10.08 |
| 2 | 10 | 45.15 | 2.21 | 19.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.161 | 4 | 1.51823 / 59 |  |
| 2 | -48.935 | 1.5 | 1.60342 / 38 |  |
| 3 | 705.736 | d3 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 |  |
| 5 | infinity | 3.2 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 |  |
| 7 | infinity | 0.8 | air |  |
| 8 | 13.39 | 4.13 | 1.60311 / 60.7 |  |
| 9 | -27.696 | 1 | 1.62004 / 36.3 |  |
| 10 | 39.075 | d10 | air |  |
| 11 | -8.788 | 1.2 | 1.49176 / 57.4 | asphere |
| 12 | 83.392 | d12 | air |  |
| 13 | 34.822 | 3.7 | 1.6968 / 55.5 |  |
| 14 | -25.282 | 0.3 | air |  |
| 15 | 78.167 | 1.2 | 1.78472 / 25.7 |  |
| 16 | 10.122 | 6 | 1.58913 / 61.2 |  |
| 17 | -25.777 | 0.3 | air |  |
| 18 | 19.414 | 3.2 | 1.6968 / 55.5 |  |
| 19 | -398.607 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -2 | 3.761E-04 | -4.312E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 5 |  | 0.55 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 10 |  | 0.55 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.12 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.90 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.36 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
