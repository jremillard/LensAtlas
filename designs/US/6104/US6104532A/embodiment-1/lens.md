# Zoom viewfinder, 0.4 to 1.2 times

- lens: US6104532A/embodiment-1
- source: US6104532A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 5 elements and 4 aspheric surfaces and shows the scene
0.4 to 1.2 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 29.7 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 29.7 | 17.345 | 1.455 | 1.5 |
| 2 | 14.6 | 8.57 | 3.657 | 6.569 |
| 3 | 9.6 | 4.484 | 11.964 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -217.7 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 6.65 | d2 | air | asphere |
| 3 | 9.174 | 2.7 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -9.65 | d4 | air |  |
| 5 | 835.985 | 1 | 1.58423 / 30.49 | element 3, asphere |
| 6 | 21.859 | d6 | air |  |
| 7 | infinity | 25 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 8 | infinity | 1 | air |  |
| 9 | 16.531 | 26.5 | 1.52542 / 55.78 | element 4 |
| 10 | infinity | 2.25 | air |  |
| 11 | 17.52 | 3.1 | 1.49241 / 57.66 | element 5 |
| 12 | -25.922 | 20 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.2121E-04 | -6.6157E-06 | 1.5806E-07 |
| 3 | 0 | -4.1686E-04 | -2.6995E-06 | 6.72E-08 |
| 5 | 0 | -3.6135E-04 | 1.2108E-05 | -7.57E-07 |
| 12 | 0 | 7.6136E-05 | 3.4507E-07 | -4.6801E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.8 |  | 0.008 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.2 |  | 0.012 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.404, 0.809, 1.216 in the positions 1 to 3;
  the light reaches the eye with 0.55 to 0.98 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The text prints +25.9220 for the radius of surface 12. It is -25.9220: with it the three printed
  magnifications follow and the light leaves nearly parallel. The second embodiment has -25.9 for
  the same lens.
- The object distance is not printed. The object is taken at infinity.
- A flare stop in front of the zooming lenses cuts off stray light. It is not in the table: see the
  text.
- The table was read by an AI from the text of the patent and traced before it was taken.
