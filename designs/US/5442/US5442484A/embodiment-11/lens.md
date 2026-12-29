# Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 11

- lens: US5442484A/embodiment-11
- source: US5442484A
- example: Embodiment 11, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.02
- f_number: 4.5
- half_field_deg: 43.31
- magnification: -0.06897
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a rear projection television with liquid crystal panels, by Mitsubishi Electric. There is
a long gap between the front group and the rest, so that a mirror fits inside the lens and folds the
light path: the set becomes thin. The lens looks at the panel straight on (telecentric), through a
glass block that stands for the prisms that join red, green and blue.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 512.2715 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.13526 | 18 | 1.69680/55.5 |  |
| 2 | 758.25591 | 0.1 | air |  |
| 3 | 185.17029 | 5 | 1.61293/37.0 |  |
| 4 | 58.1406 | 22.16 | air |  |
| 5 | 469.20601 | 4 | 1.63854/55.4 |  |
| 6 | 71.34215 | 95 | air |  |
| 7 | 278.16884 | 14 | 1.69894/30.1 |  |
| 8 | -115.96523 | 3.31 | air |  |
| 9 | infinity | 58.35 | air | stop |
| 10 | -57.07889 | 5.68 | 1.84666/23.8 |  |
| 11 | 186.26313 | 26.16 | 1.69680/55.5 |  |
| 12 | -57.43884 | 0.1 | air |  |
| 13 | 123.85803 | 23 | 1.62299/58.1 |  |
| 14 | -141.04934 | 0.1 | air |  |
| 15 | -508.72473 | 3 | 1.49154/57.8 | asphere |
| 16 | -1162.01899 | 20 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.38119 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 102.60548 | 3.26666E-08 | 7.6066E-11 | 1.05266E-14 | 9.18507E-18 |
| 16 | -2000 | 4.0805E-07 | 5.35449E-11 | 4.45331E-14 | 5.17802E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.02 | mm | 0.164 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- Focal length of the first group: printed -80.97, calculated -81.43.
- The table was read by an AI from the text of the patent and traced before it was taken.
