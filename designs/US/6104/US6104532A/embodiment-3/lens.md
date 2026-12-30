# Zoom viewfinder, 0.45 to 1.8 times

- lens: US6104532A/embodiment-3
- source: US6104532A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 6 elements and 4 aspheric surfaces and shows the scene
0.45 to 1.8 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 27.4 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 27.4 | 3.99 | 18.96 | 1 | 1.94 |
| 2 | 13.2 | 6.19 | 8.17 | 1.68 | 9.85 |
| 3 | 6.5 | 6.37 | 1 | 9.81 | 8.72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.07 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 6.225 | d2 | air |  |
| 3 | -26.31 | 1.2 | 1.58423 / 30.49 | element 2 |
| 4 | 19.52 | d4 | air | asphere |
| 5 | 9.518 | 2.91 | 1.5254 / 56.25 | element 3, asphere |
| 6 | -10.651 | d6 | air |  |
| 7 | 84.405 | 1 | 1.58423 / 30.49 | element 4, asphere |
| 8 | 14.022 | d8 | air |  |
| 9 | infinity | 25.28 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | 1 | air |  |
| 11 | 18.237 | 26.5 | 1.5254 / 56.25 | element 5 |
| 12 | infinity | 2.25 | air |  |
| 13 | 15.582 | 3.79 | 1.49241 / 57.66 | element 6 |
| 14 | -31.537 | 20 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.29E-04 | 4.2007E-06 | -4.748E-08 |
| 5 | 0 | -4.4328E-04 | 2.4458E-06 | -4.1813E-08 |
| 7 | 0 | -1.6696E-04 | -8.5261E-07 | -6.2654E-08 |
| 14 | 0 | 8.0013E-05 | -9.7566E-08 | 4.7291E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.9 |  | 0.009 | printed | Embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.8 |  | 0.018 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.447, 0.897, 1.813 in the positions 1 to 3;
  the light reaches the eye with -0.45 to 0.62 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The text prints +10.6510 for the radius of surface 6. It is -10.6510: with it the three printed
  magnifications follow and the light leaves nearly parallel.
- The text prints -4.2007E-6 for A6 of surface 4. It is taken as positive: rays through the pupil of
  the eye then leave within 1 dioptre over the whole field at all three magnifications, with the
  minus sign they differ by up to 9 dioptres. The second embodiment has a positive term here too.
- The patent names the seventh surface twice in the list of aspheric terms. The second set belongs
  to surface 14, which the lens table marks as aspheric.
- The object distance is not printed. The object is taken at infinity.
- A flare stop in front of the zooming lenses cuts off stray light. It is not in the table: see the
  text.
- The table was read by an AI from the text of the patent and traced before it was taken.
