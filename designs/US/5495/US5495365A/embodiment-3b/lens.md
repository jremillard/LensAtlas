# Zoom viewfinder, 0.44 to 0.75 times

- lens: US5495365A/embodiment-3b
- source: US5495365A
- example: Embodiment 3b in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system". It has 7
elements and 5 aspheric surfaces and shows the scene 0.44 to 0.75 times as large as the bare eye
sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 26.9 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 26.9 | 9.2653 | 12.0428 | 0.9192 |
| 2 | not given | 4.3636 | 11.5399 | 5.8828 |
| 3 | 16.3 | 3.1135 | 8.7054 | 9.7197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.7011 | 0.999 | 1.58423 / 30.49 | element 1 |
| 2 | 9.5869 | d2 | air | asphere |
| 3 | 4.021 | 1.499 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 4.5664 | d4 | air |  |
| 5 | 16.9462 | 3.25 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -15.4663 | d6 | air |  |
| 7 | 18.9566 | 20.5 | 1.49241 / 57.66 | element 4, asphere |
| 8 | infinity | 0.5 | air |  |
| 9 | 119.7271 | 21 | 1.49241 / 57.66 | element 5 |
| 10 | infinity | 1.999 | air |  |
| 11 | 18.781 | 3.5 | 1.49241 / 57.66 | element 6, asphere |
| 12 | -21.7183 | 0.2 | air |  |
| 13 | 18.1996 | 2 | 1.49241 / 57.66 | element 7 |
| 14 | 26.2175 | 15.989 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.1117 | -6.5588E-04 | -5.7034E-06 | 3.3129E-07 | -1.1289E-08 |
| 3 | -0.2385 | -9.4324E-04 | -9.1685E-06 | 2.2204E-06 | -3.24E-07 |
| 5 | 2.9228 | -1.2187E-04 | -3.916E-06 | 1.8493E-07 | -3.4037E-09 |
| 7 | -0.5904 | -2.8892E-05 | -7.63E-07 | 9.2888E-08 | -3.7589E-09 |
| 11 | 0 | -6.2557E-05 | 1.9878E-07 | -6.0456E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.44 |  | 0.006 | printed | Embodiment 3b in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.75 |  | 0.0075 | printed | Embodiment 3b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.442, 0.595, 0.748 in the positions 1 to 3;
  the light reaches the eye with -0.44 to -0.31 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- Panoramic pictures: the eyepiece is changed so that the picture looks 1.2 times as large. The
  ordinary setting is the lens 3a.
- The table gives P = 1 + K; K here is P - 1.
- The long blocks are the prisms that turn the picture upright, drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
