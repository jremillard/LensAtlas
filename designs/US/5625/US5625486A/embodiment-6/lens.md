# Viewfinder, 0.5 times

- lens: US5625486A/embodiment-6
- source: US5625486A
- example: Embodiment 6 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type viewfinder optical
system". It has 8 elements and 2 aspheric surfaces and shows the scene 0.5 times as large as the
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
- Half field: 28.1 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.95 | 1.74077 / 27.79 | element 1 |
| 2 | -3.001 | 1 | 1.741 / 52.68 | element 2 |
| 3 | infinity | 1.6 | air |  |
| 4 | -3.9776 | 2 | 1.68893 / 31.08 | element 3 |
| 5 | -5.7071 | 0.2 | air |  |
| 6 | 18.9719 | 4 | 1.56384 / 60.69 | element 4 |
| 7 | -9.4531 | 0.2 | air | asphere |
| 8 | 25.2689 | 2.8 | 1.48749 / 70.2 | element 5 |
| 9 | 54.4602 | 1.5 | air |  |
| 10 | infinity | 11.1 | air | intermediate picture, frame |
| 11 | 18.0675 | 3 | 1.4645 / 65.94 | element 6 |
| 12 | -62.1293 | 2 | air |  |
| 13 | -71.1663 | 24.362 | 1.713 / 53.84 | element 7 |
| 14 | 11.6698 | 4.5 | 1.874 / 35.26 | element 8 |
| 15 | -26.9629 | 15.6 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.0118 | 2.6774E-04 | 1.7775E-06 | -6.323E-10 | 2.2466E-10 |
| 15 | -1.9045 | 1.5438E-05 | 2.3061E-07 | 2.8049E-09 | -8.2493E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.499; the light reaches the eye with -0.51
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
