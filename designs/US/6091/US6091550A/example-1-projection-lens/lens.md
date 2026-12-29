# Wide-angle projection lens for reflective liquid crystal panels, F/2.7, screen at 845 mm

- lens: US6091550A/example-1-projection-lens
- source: US6091550A
- example: example 1, projection optical system OP1, table 1, in text.md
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
- Entrance pupil diameter 10.29.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.0087 | 3.32 | 1.49300 / 58.34 |  |
| 2 | 21.0644 | 13.69 | air | asphere |
| 3 | -161.7495 | 2 | 1.83408 / 41.42 |  |
| 4 | 34.7412 | 32.3 | air |  |
| 5 | infinity | 4 | air | aperture stop |
| 6 | 99.8363 | 7.42 | 1.75275 / 32.43 |  |
| 7 | -98.174 | 34.82 | air |  |
| 8 | 60.073 | 20 | 1.51996 / 66.17 |  |
| 9 | -46.7347 | 1.47 | air |  |
| 10 | -44.14 | 8 | 1.84349 / 23.74 |  |
| 11 | 169.1924 | 1.03 | air |  |
| 12 | 79.6914 | 10 | 1.52661 / 58.17 |  |
| 13 | -104.8306 | 14.34 | air |  |
| 14 | 214.0223 | 13.1 | 1.49300 / 58.34 | asphere |
| 15 | -60.5367 | 11.3 | air |  |
| 16 | infinity | 41.23 | 1.51680 / 64.20 | color prism |
| 17 | infinity | 6 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.0812 | -5.62196E-06 | 1.09438E-08 | -1.32364E-10 | 2.89984E-13 | -6.73542E-17 | -8.2521E-19 |
| 14 | 0 | -5.43102E-06 | 2.217E-10 | -5.54474E-13 | -1.24165E-16 | 2.82502E-19 | 7.35801E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 6 | mm | 0.024 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror that folds the light is left out of the table. It is flat and lies in the space with
  the stop.
- Aperture: the patent gives only the F-number 2.7. The entrance pupil is the calculated focal
  length, 27.78 mm, divided by the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
