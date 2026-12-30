# Zoom telescope, angular magnification 5 to 10.01

- lens: US6577449B1/embodiment-1
- source: US6577449B1
- example: Embodiment 1, in text.md
- type: afocal telescope
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system with variable magnification: the eye looks through it and sees the object 5 to
10.01 times as large as without it. The patent's title is "Telescopic zoom lens system". Prisms are
listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 30 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d3 | d9 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5 | 5.2 | 9.21 | 11.58 | 1.22 | 13 |
| 2 | 10 | 2.5 | 29.98 | 2.28 | 10.52 | 12.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.066 | 4 | 1.51633 / 64.1 |  |
| 2 | -40.857 | 1.5 | 1.59551 / 39.2 |  |
| 3 | 783.786 | d3 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 |  |
| 5 | infinity | 0.5 | air |  |
| 6 | infinity | 30 | 1.56883 / 56.3 |  |
| 7 | infinity | 0.5 | air |  |
| 8 | 12.307 | 2.63 | 1.497 / 81.6 |  |
| 9 | 37.161 | d9 | air |  |
| 10 | -8 | 1.2 | 1.49176 / 57.4 | asphere |
| 11 | 47.361 | d11 | air |  |
| 12 | -65.693 | 1.94 | 1.58913 / 61.2 |  |
| 13 | -17.037 | 10.04 | air |  |
| 14 | 111.047 | 1.2 | 1.78472 / 25.7 |  |
| 15 | 11.503 | 6.47 | 1.60311 / 60.7 |  |
| 16 | -14.92 | 0.3 | air |  |
| 17 | 20.577 | 3.5 | 1.6968 / 55.5 |  |
| 18 | -43.205 | d18 | air | |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -1 | 3.059E-04 | -6.489E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 5 |  | 0.55 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 10 |  | 0.55 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.18 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.92 to -0.85 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.31 dioptres of that.
- Field: the table prints W, "real field of view", without saying if it is half of it. The text
  wants a wide apparent field that stays the same over the zoom. As halves, the angles give 24
  degrees, or 48 in all, at the eye; so they are read as halves.
- The table was read by a program and not by a person.
