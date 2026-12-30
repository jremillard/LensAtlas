# Optical finder of an electronic camera, Table 4

- lens: US6081374A/table-4
- source: US6081374A
- example: Embodiment 2, Table 4 in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: AI

## Description

The finder path of a system by Asahi (Pentax). It uses the objective of the camera. A beam splitter
sends part of the light through a negative lens and a condenser to a real picture, then through a
long prism to the eyepiece. The picture field is 29.4 degrees to each side.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.5 mm for
  drawings.
- Half field: 29.4 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.606 | 1.46 | 1.84666 / 23.8 | element 1 |
| 2 | infinity | 0.57 | air |  |
| 3 | -40 | 1.3 | 1.6691 / 55.4 | element 2 |
| 4 | 5 | 13.24 | air | asphere |
| 5 | 6.123 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | -55.21 | 0.59 | air |  |
| 7 | -9.763 | 0.8 | 1.68893 / 31.1 | element 4 |
| 8 | 5 | 1.54 | air |  |
| 9 | 11.19 | 1.8 | 1.72916 / 54.7 | element 5 |
| 10 | -8.146 | 0.8 | air |  |
| 11 | infinity | 6.6 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 2.21 | air |  |
| 13 | -5.627 | 1.2 | 1.6968 / 55.5 | element 7 |
| 14 | -23.765 | 4.36 | air |  |
| 15 | 11.368 | 3 | 1.834 / 37.2 | element 8 |
| 16 | infinity | 3.5 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 | element 9 |
| 18 | infinity | 3.8 | air |  |
| 19 | infinity | 23.5 | 1.49176 / 57.4 | element 10 |
| 20 | infinity | 1.5 | air |  |
| 21 | 19.32 | 2.6 | 1.49176 / 57.4 | element 11, asphere |
| 22 | -24.33 | 1.5 | air |  |
| 23 | infinity | 1.2 | 1.49176 / 57.4 | element 12 |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -9E-04 | -1.34E-06 | -1.99E-06 |
| 21 | 0 | -5.2E-05 | -1.13E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_out | angle of the chief ray at the eye | object at 29.4 degrees, eye 12 mm behind the last surface | 11.2 | deg | 0.6 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism with three reflecting faces is listed as a plain block.
- The table of the patent begins behind the objective; surfaces 1 to 10 are those of Table 3.
- Printed eye relief 12 mm and eye ring 4.5 mm.
- The light leaves with -1.0 dioptres (1/m; negative: as from an object in front of the eye). One
  wrong radius would change that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
