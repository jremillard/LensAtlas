# Viewfinder, 0.37 times

- lens: US5625486A/embodiment-2
- source: US5625486A
- example: Embodiment 2 in text.md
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
system". It has 2 elements and 4 aspheric surfaces and shows the scene 0.37 times as large as the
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
| 1 | 5.6903 | 11.64 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -6.1681 | 2.85 | air | asphere |
| 3 | infinity | 16.4 | air | intermediate picture, frame |
| 4 | 16.6575 | 21.04 | 1.49241 / 57.66 | element 2, asphere |
| 5 | -23.1695 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6537 | -2.1549E-03 | 1.6141E-04 | -7.4217E-06 | 2.0447E-07 |
| 2 | 0.6794 | 1.4189E-03 | 1.1025E-04 | -1.0161E-05 | 3.6684E-07 |
| 4 | 0.8088 | -2.5206E-05 | -1.4082E-06 | 2.2519E-08 | -2.8974E-10 |
| 5 | 0 | 7.1679E-05 | 1.3972E-06 | 2.8101E-08 | 3.5384E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.37 |  | 0.006 | printed | Embodiment 2 in text.md |
| front | focal length of surfaces 1 to 2 |  | 8.89 | mm | 0.02 | printed | Embodiment 2 in text.md |
| eyepiece | focal length of surfaces 4 to 5 |  | 23.83 | mm | 0.06 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.373; the light reaches the eye with -0.59
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
