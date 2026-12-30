# Viewfinder, 0.36 times

- lens: US5625486A/embodiment-1
- source: US5625486A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type viewfinder optical
system". It has 2 elements and 4 aspheric surfaces and shows the scene 0.36 times as large as the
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
| 1 | 5.7074 | 11.64 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -6.1452 | 2.85 | air | asphere |
| 3 | infinity | 3 | air | intermediate picture, frame |
| 4 | 23.2658 | 34.163 | 1.49241 / 57.66 | element 2, asphere |
| 5 | -12.9811 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7838 | -2.2593E-03 | 1.6346E-04 | -8.9885E-06 | 3.4262E-07 |
| 2 | 0.6445 | 1.6136E-03 | 1.0793E-04 | -1.024E-05 | 3.6973E-07 |
| 4 | 0.7978 | -2.5619E-05 | -1.4114E-06 | 2.276E-08 | -2.8063E-10 |
| 5 | 0 | 7.2202E-05 | 1.4167E-06 | 2.7998E-08 | 6.5208E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.36 |  | 0.006 | printed | Embodiment 1 in text.md |
| front | focal length of surfaces 1 to 2 |  | 8.89 | mm | 0.02 | printed | Embodiment 1 in text.md |
| eyepiece | focal length of surfaces 4 to 5 |  | 24.56 | mm | 0.06 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.362; the light reaches the eye with -0.48
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
