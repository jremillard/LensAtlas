# Optical finder of an electronic camera, Table 2

- lens: US6081374A/table-2
- source: US6081374A
- example: Embodiment 1, Table 2 in text.md
- type: viewfinder
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: AI

## Description

The finder path of a system by Asahi (Pentax). It uses the objective of the camera. A beam splitter
sends part of the light through a negative lens and a condenser to a real picture, then through a
long prism to the eyepiece. The picture field is 29.1 degrees to each side.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.4 mm for
  drawings.
- Half field: 29.1 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.083 | 2.05 | 1.80518 / 25.4 | element 1 |
| 2 | -300 | 0.1 | air |  |
| 3 | 11.634 | 1 | 1.804 / 46.6 | element 2 |
| 4 | 5.249 | 2.29 | air |  |
| 5 | -10.075 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | -496.238 | 10.45 | air |  |
| 7 | 5.637 | 1.2 | 1.72342 / 37.9 | element 4 |
| 8 | 25 | 0.3 | air |  |
| 9 | -9.26 | 0.8 | 1.69895 / 30.1 | element 5 |
| 10 | 7.04 | 0.64 | air |  |
| 11 | -57.15 | 1.1 | 1.6516 / 58.5 | element 6 |
| 12 | -8.873 | 0.1 | air |  |
| 13 | 11.525 | 1.8 | 1.58913 / 61.2 | element 7 |
| 14 | -9.471 | 0.8 | air |  |
| 15 | infinity | 5.8 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | 2.15 | air |  |
| 17 | -7.64 | 1.2 | 1.6968 / 55.5 | element 9 |
| 18 | -99 | 4.77 | air |  |
| 19 | 11.614 | 3 | 1.834 / 37.2 | element 10 |
| 20 | infinity | 3.5 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.1 | element 11 |
| 22 | infinity | 3.8 | air |  |
| 23 | infinity | 23.5 | 1.49176 / 57.4 | element 12 |
| 24 | infinity | 1.5 | air |  |
| 25 | 19.32 | 2.6 | 1.49176 / 57.4 | element 13, asphere |
| 26 | -24.33 | 1.5 | air |  |
| 27 | infinity | 1.2 | 1.49176 / 57.4 | element 14 |
| 28 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 25 | 0 | -5.2E-05 | -1.13E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_out | angle of the chief ray at the eye | object at 29.1 degrees, eye 12 mm behind the last surface | 11 | deg | 0.6 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism with three reflecting faces is listed as a plain block.
- The table of the patent begins behind the objective; surfaces 1 to 14 are those of Table 1.
- Printed eye relief 12 mm and eye ring 4.7 mm.
- The light leaves with -1.0 dioptres (1/m; negative: as from an object in front of the eye). One
  wrong radius would change that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
