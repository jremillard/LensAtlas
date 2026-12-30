# Optical finder of an electronic camera, Table 6

- lens: US6081374A/table-6
- source: US6081374A
- example: Embodiment 3, Table 6 in text.md
- type: viewfinder
- elements: 12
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
| 1 | 100 | 1.3 | 1.66625 / 55.2 | element 1, asphere |
| 2 | 4.624 | 2.33 | air |  |
| 3 | 6.7 | 1.2 | 1.78472 / 25.7 | element 2 |
| 4 | 8.58 | 12.64 | air |  |
| 5 | 6.818 | 1.75 | 1.804 / 46.6 | element 3 |
| 6 | -117.78 | 0.2 | air |  |
| 7 | -13.7 | 0.8 | 1.68893 / 31.1 | element 4 |
| 8 | 6.08 | 0.26 | air |  |
| 9 | 11.166 | 1.7 | 1.7725 / 49.6 | element 5 |
| 10 | -11.166 | 0.8 | air |  |
| 11 | infinity | 6.6 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 2.8 | air |  |
| 13 | -5.83 | 1.2 | 1.83481 / 42.7 | element 7 |
| 14 | -14.677 | 4.84 | air |  |
| 15 | 23.065 | 3 | 1.834 / 37.2 | element 8 |
| 16 | -23.065 | 3.5 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 | element 9 |
| 18 | infinity | 4.3 | air |  |
| 19 | infinity | 23.5 | 1.49176 / 57.4 | element 10 |
| 20 | infinity | 3.5 | air |  |
| 21 | 10.937 | 6.5 | 1.49176 / 57.4 | element 11, asphere |
| 22 | 139.719 | 3 | air | asphere |
| 23 | infinity | 1.2 | 1.49176 / 57.4 | element 12 |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.91E-04 | 0 | -7.2E-08 |
| 21 | 0 | 5.62E-05 | 1.79E-06 | 0 |
| 22 | 0 | 2.3E-04 | 5.64E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_out | angle of the chief ray at the eye | object at 29.1 degrees, eye 12 mm behind the last surface | 10.8 | deg | 0.6 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism with three reflecting faces is listed as a plain block.
- The table of the patent begins behind the objective; surfaces 1 to 10 are those of Table 5.
- Printed eye relief 12 mm and eye ring 4.7 mm.
- The light leaves with -1.0 dioptres (1/m; negative: as from an object in front of the eye). One
  wrong radius would change that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
