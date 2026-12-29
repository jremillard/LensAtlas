# Wide-angle projection lens for reflective liquid crystal panels, F/2.7, screen at 845 mm

- lens: US6091550A/example-2-projection-lens
- source: US6091550A
- example: example 2, projection optical system OP1, table 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.7
- wavelength_um: 0.5876
- reading: AI

## Description

The projection lens of a projector with three reflective liquid crystal panels, by Minolta. The
front group is strongly negative, which gives a wide picture; behind it a mirror folds the light by
a right angle. The long glass block behind the lens is the prism that splits and joins the colors.
The table runs from the screen to the panels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 10.37.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.531 | 5 | 1.49300 / 58.34 |  |
| 2 | 22.3378 | 18.65 | air | asphere |
| 3 | -92.2092 | 2 | 1.85000 / 40.04 |  |
| 4 | 28.2673 | 32.25 | air |  |
| 5 | infinity | 4 | air | aperture stop |
| 6 | 101.4209 | 7.42 | 1.78413 / 34.93 |  |
| 7 | -78.8575 | 33.19 | air |  |
| 8 | 58.2656 | 17.79 | 1.48750 / 70.44 |  |
| 9 | -46.7277 | 1.41 | air |  |
| 10 | -42.3044 | 2 | 1.84699 / 25.00 |  |
| 11 | 139.4807 | 0.01 | air |  |
| 12 | 86.9467 | 8.31 | 1.48750 / 70.44 |  |
| 13 | -88.0848 | 25.85 | air |  |
| 14 | 75.8363 | 14.56 | 1.49300 / 58.34 | asphere |
| 15 | -88.1819 | 10.35 | air |  |
| 16 | infinity | 41.23 | 1.51680 / 64.20 | color prism |
| 17 | infinity | 6 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.1173 | -8.62873E-06 | 3.19882E-08 | -1.67085E-10 | 2.48803E-13 | -6.12963E-18 | -4.44236E-19 |
| 14 | 0 | -4.38734E-06 | 1.05685E-09 | -8.03644E-13 | -7.75876E-16 | 7.21641E-20 | 1.05743E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 6 | mm | 0.024 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror that folds the light is left out of the table. It is flat and lies in the space with
  the stop.
- Aperture: the patent gives only the F-number 2.7. The entrance pupil is the calculated focal
  length, 27.99 mm, divided by the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
