# Zoom viewfinder, 0.45 to 1.8 times

- lens: US6104532A/embodiment-2
- source: US6104532A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 6 elements and 5 aspheric surfaces and shows the scene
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
- Half field: 28.1 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 28.1 | 21.62 | 1 | 1.89 |
| 2 | 13.7 | 10.06 | 1.49 | 10.52 |
| 3 | 6.7 | 1 | 12.26 | 4.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.827 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 6.725 | 3.3 | air | asphere |
| 3 | 40.259 | 1.2 | 1.58423 / 30.49 | element 2 |
| 4 | 12.529 | d4 | air | asphere |
| 5 | 10.285 | 4 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.675 | d6 | air |  |
| 7 | -174.895 | 1 | 1.58423 / 30.49 | element 4, asphere |
| 8 | 18.9 | d8 | air |  |
| 9 | infinity | 28 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | 1 | air |  |
| 11 | 19 | 20 | 1.49241 / 57.66 | element 5 |
| 12 | infinity | 6.2 | air |  |
| 13 | 17.5 | 3.1 | 1.49241 / 57.66 | element 6 |
| 14 | -25.9 | 20 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.2874E-04 | -1.1859E-06 | 4.7707E-07 |
| 4 | 0 | -5.2663E-04 | 4.464E-06 | -2.8524E-07 |
| 5 | 0 | -4.6494E-04 | 2.7284E-06 | -1.0533E-07 |
| 7 | 0 | -7.6338E-05 | -5.474E-06 | 2.0688E-07 |
| 14 | 0 | 7.4132E-05 | -2.53E-07 | 2.596E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.9 |  | 0.009 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.8 |  | 0.018 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.448, 0.898, 1.812 in the positions 1 to 3;
  the light reaches the eye with -0.42 to 0.60 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The radius of surface 7 has aspheric terms that the text prints as "E = E -7.6338 x 10^-5" and "G
  = G 2.0688 x 10^-7".
- The object distance is not printed. The object is taken at infinity.
- A flare stop in front of the zooming lenses cuts off stray light. It is not in the table: see the
  text.
- The table was read by an AI from the text of the patent and traced before it was taken.
