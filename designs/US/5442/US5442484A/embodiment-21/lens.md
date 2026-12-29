# Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 21

- lens: US5442484A/embodiment-21
- source: US5442484A
- example: Embodiment 21, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.0
- f_number: 4.5
- half_field_deg: 42.55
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

- Object at a distance of 503.9493 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 817.8637 | 23.95 | 1.49154/57.8 | asphere |
| 2 | 1132.0553 | 0.99 | air | asphere |
| 3 | 342.82557 | 17 | 1.69680/55.5 |  |
| 4 | 3105.23658 | 0.22 | air |  |
| 5 | 4134.01653 | 6 | 1.61293/37.0 |  |
| 6 | 58.61559 | 16.88 | air |  |
| 7 | 139.01296 | 5 | 1.63854/55.4 |  |
| 8 | 65.3502 | 104.43 | air |  |
| 9 | 339.98114 | 30 | 1.80518/25.5 |  |
| 10 | -155.67589 | 8.11 | air |  |
| 11 | infinity | 64.91 | air | stop |
| 12 | -135.31259 | 19.58 | 1.80518/25.5 |  |
| 13 | 77.61582 | 23 | 1.72916/54.7 |  |
| 14 | -103.27451 | 0.2 | air |  |
| 15 | 1141.72544 | 17.28 | 1.69680/55.5 |  |
| 16 | -229.34545 | 0.2 | air |  |
| 17 | 197.29088 | 24.94 | 1.69680/55.5 |  |
| 18 | 17773.90764 | 20 | air |  |
| 19 | infinity | 71 | 1.51680/64.2 |  |
| 20 | infinity | 16.52178 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 43.136111 | 1.08317E-07 | -2.82015E-12 | -2.40621E-17 | 3.74139E-21 |
| 2 | -6.226369 | 6.60407E-10 | -1.18567E-13 | -3.8626E-18 | 1.55721E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41 | mm | 0.164 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- Focal length of the first group: printed -72.66, calculated -73.10.
- The table was read by an AI from the text of the patent and traced before it was taken.
