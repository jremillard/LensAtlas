# Viewfinder, 0.41 times

- lens: US5625486A/embodiment-3
- source: US5625486A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type viewfinder optical
system". It has 2 elements and 4 aspheric surfaces and shows the scene 0.41 times as large as the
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
- Half field: 27.5 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6585 | 11.64 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -6.2126 | 2.85 | air | asphere |
| 3 | infinity | 17.539 | air | intermediate picture, frame |
| 4 | 16.4143 | 12.443 | 1.49241 / 57.66 | element 2, asphere |
| 5 | -23.0257 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6634 | -2.1656E-03 | 1.6653E-04 | -7.0907E-06 | 1.2728E-07 |
| 2 | 0.625 | 1.4678E-03 | 1.1002E-04 | -1.0114E-05 | 3.6997E-07 |
| 4 | 1.0393 | -1.5526E-05 | -1.3236E-06 | 2.053E-08 | -5.975E-10 |
| 5 | 0 | 6.0567E-05 | 1.108E-06 | 2.4841E-08 | 2.2928E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.41 |  | 0.006 | printed | Embodiment 3 in text.md |
| front | focal length of surfaces 1 to 2 |  | 8.89 | mm | 0.02 | printed | Embodiment 3 in text.md |
| eyepiece | focal length of surfaces 4 to 5 |  | 21.72 | mm | 0.06 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.410; the light reaches the eye with -0.67
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
