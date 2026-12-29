# Wide-angle projection lens for reflective liquid crystal panels, F/2.5, screen at 845 mm

- lens: US6091550A/example-3-projection-lens
- source: US6091550A
- example: example 3, projection optical system OP1, table 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.5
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
- Stop: surface 7.
- Entrance pupil diameter 11.09.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.0762 | 5.89 | 1.75450 / 51.57 |  |
| 2 | 27.772 | 10.26 | air | asphere |
| 3 | 56.287 | 2.2 | 1.75450 / 51.57 |  |
| 4 | 23.4777 | 28.17 | air |  |
| 5 | 55.2196 | 4.49 | 1.74799 / 24.35 |  |
| 6 | 159.0913 | 10.94 | air |  |
| 7 | infinity | 30 | air | aperture stop |
| 8 | 75.1512 | 12.83 | 1.75486 / 51.51 |  |
| 9 | -63.717 | 8.32 | air |  |
| 10 | -42.6588 | 2.2 | 1.80851 / 23.04 |  |
| 11 | 281.4816 | 0.1 | air |  |
| 12 | 128.9753 | 10.4 | 1.48749 / 70.44 |  |
| 13 | -70.815 | 15.58 | air |  |
| 14 | 47.7779 | 9.59 | 1.49300 / 58.34 | asphere |
| 15 | -1120.8501 | 1.17 | air |  |
| 16 | infinity | 41.23 | 1.51680 / 64.20 | color prism |
| 17 | infinity | 16.6 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.77475E-06 | -1.25468E-08 | 9.31525E-12 | 2.79299E-15 | -2.80032E-17 |
| 14 | 0 | -3.07903E-06 | -5.12639E-10 | -3.36445E-14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 16.6 | mm | 0.0664 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 2 is printed as -2.77475e-5. With -2.77475e-6 all rays from the center of the screen
  meet within 0.16 mm on the axis (1.35 mm with the printed value), and pictures of points up to the
  corner of the panel are sharp within 0.06 mm, as in the other two examples. So -2.77475e-6 is
  used.
- The mirror that folds the light is left out of the table. It is flat and lies in the space with
  the stop.
- Aperture: the patent gives only the F-number 2.5. The entrance pupil is the calculated focal
  length, 27.74 mm, divided by the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
