# Viewfinder, angular magnification 0.45

- lens: US5880881A/embodiment-2
- source: US5880881A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.45 times as large as without it. The
patent's title is "Real image mode finder optical system". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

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
- Half field: 27.1 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.641 | 6 | 1.49241 / 57.66 | asphere |
| 2 | -5.046 | 0.5 | air | asphere |
| 3 | infinity | 9.5 | 1.49241 / 57.66 |  |
| 4 | infinity | 1 | air |  |
| 5 | 60 | 27 | 1.49241 / 57.66 |  |
| 6 | infinity | 0.4 | air |  |
| 7 | 19.625 | 2.8 | 1.49241 / 57.66 | asphere |
| 8 | -17.916 | 16 | air |  |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.2 | -3.4264E-04 | -3.5389E-05 | -5.5786E-07 |
| 2 | -0.25 | 1.0533E-03 | -1.2014E-05 | 2.4697E-07 |
| 7 | 0.5 | -9.8674E-05 | 1.0351E-06 | -2.2932E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.45 |  | 0.0018 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.01 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- The table was read by a program and not by a person.
