# Viewfinder, 0.5 times

- lens: US5625486A/embodiment-5
- source: US5625486A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type viewfinder optical
system". It has 4 elements and 2 aspheric surfaces and shows the scene 0.5 times as large as the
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
| 1 | 10.1727 | 17.169 | 1.92286 / 21.29 | element 1, asphere |
| 2 | -6.6274 | 1.646 | air |  |
| 3 | infinity | 3.8 | air | intermediate picture, frame |
| 4 | -11.9717 | 5 | 1.72916 / 54.68 | element 2 |
| 5 | -8.4262 | 2.5 | air |  |
| 6 | 94.853 | 3 | 1.713 / 53.84 | element 3 |
| 7 | -49.3032 | 1 | air |  |
| 8 | -42.6773 | 21.673 | 1.92286 / 21.29 | element 4 |
| 9 | -26.306 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2057 | -2.9767E-05 | 6.3242E-06 | -7.9593E-08 | -4.5275E-09 |
| 9 | -0.4804 | 3.1569E-05 | -2.1805E-07 | 1.2914E-08 | -7.3033E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.498; the light reaches the eye with -0.51
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
