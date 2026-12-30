# Viewfinder, 0.362 times

- lens: US5625486A/embodiment-9
- source: US5625486A
- example: Embodiment 9 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type viewfinder optical
system". It has 3 elements and 2 aspheric surfaces and shows the scene 0.362 times as large as the
bare eye sees it.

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
- Half field: 27 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9748 | 11.06 | 1.49241 / 57.66 | element 1 |
| 2 | -6.4204 | 1.85 | air | asphere |
| 3 | 16.3146 | 2.6 | 1.49241 / 57.66 | element 2 |
| 4 | -33.121 | 1.85 | air |  |
| 5 | infinity | 0.644 | air | intermediate picture, frame |
| 6 | -481.8133 | 34.156 | 1.49241 / 57.66 | element 3 |
| 7 | -11.7328 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.5652 | 1.6827E-03 | 1.1407E-04 | -1.3833E-05 | 3.9785E-07 |
| 7 | 0.0733 | 5.3148E-05 | 1.9985E-06 | 1.3379E-06 | -1.3279E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.362 |  | 0.006 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.364; the light reaches the eye with -0.48
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
