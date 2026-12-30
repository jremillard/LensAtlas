# Viewfinder, 0.5 times

- lens: US5625486A/embodiment-4
- source: US5625486A
- example: Embodiment 4 in text.md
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
| 1 | infinity | 9.65 | 1.741 / 52.68 | element 1 |
| 2 | -3.001 | 1 | 1.74077 / 27.79 | element 2 |
| 3 | infinity | 1.6 | air |  |
| 4 | -2.9026 | 2 | 1.713 / 53.84 | element 3 |
| 5 | -4.6127 | 0.2 | air |  |
| 6 | 29.7112 | 4 | 1.58313 / 59.36 | element 4 |
| 7 | -6.9363 | 0.2 | air | asphere |
| 8 | 12.9332 | 2.8 | 1.48749 / 70.2 | element 5 |
| 9 | 15.0355 | 1.25 | air |  |
| 10 | infinity | 12.428 | air | intermediate picture, frame |
| 11 | -9.0117 | 5 | 1.72916 / 54.68 | element 6 |
| 12 | -9.4143 | 2.5 | air |  |
| 13 | 72.1496 | 3 | 1.713 / 53.84 | element 7 |
| 14 | -47.4731 | 1 | air |  |
| 15 | -53.7255 | 21.649 | 1.92286 / 21.29 | element 8 |
| 16 | -26.1802 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.087 | 3.2815E-04 | 4.659E-06 | 1.9283E-08 | 1.3396E-09 |
| 16 | 2.2208 | 2.6368E-05 | -3.4382E-07 | 6.7396E-09 | -6.4121E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 9 is printed as 5.0355; 15.0355 is used, the first digit is lost: with it
  the magnification is the printed 0.5 and the light reaches the eye with -0.5 diopters, as in
  embodiments 5 to 8.
- Calculated for an object at infinity: magnification 0.503; the light reaches the eye with -0.52
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
