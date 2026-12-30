# Zoom viewfinder with a picture inside for ordinary photography, 5 elements, 0.38 to 0.66 times

- lens: US5392084A/ordinary-embodiment-2
- source: US5392084A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.4 to 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Variable magnification finder
optical system". It has 5 elements and 4 aspheric surfaces and shows the scene 0.38 to 0.66 times as
large as the bare eye sees it.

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
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 26.4 | 9.889 | 1.925 | 1 |
| 2 | 19.7 | 6.845 | 3.901 | 1 |
| 3 | 14.8 | 4.509 | 6.54 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.741 | 1 | 1.584 / 30.5 | element 1 |
| 2 | 6.756 | d2 | air | asphere |
| 3 | 8.057 | 3.99 | 1.492 / 57.7 | element 2, asphere |
| 4 | -8.002 | d4 | air |  |
| 5 | -7.061 | 3.2 | 1.492 / 57.7 | element 3, asphere |
| 6 | -7.89 | d6 | air |  |
| 7 | infinity | 17.55 | 1.492 / 57.7 | plate or prism, drawn straight |
| 8 | infinity | 1 | air |  |
| 9 | 10.873 | 28.09 | 1.492 / 57.7 | element 4 |
| 10 | infinity | 2 | air |  |
| 11 | 11.281 | 5 | 1.492 / 57.7 | element 5, asphere |
| 12 | -314.523 | 16.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.7052E-04 | 4.5701E-05 | -3.3507E-06 |
| 3 | 0 | -7.2331E-04 | 4.4191E-06 | -9.9811E-07 |
| 5 | 0 | -2.1615E-04 | -1.7438E-04 | 1.9939E-05 |
| 11 | 0 | -1.6331E-04 | 2.128E-06 | -4.4546E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.38 |  | 0.012 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.5 |  | 0.012 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.66 |  | 0.012 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.377, 0.496, 0.655 in the positions 1 to 3;
  the light reaches the eye with -0.51 to -0.44 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The two blocks of glass are prisms, drawn straight. The field frame stands between surfaces 8 and
  9.
- Between ordinary and panoramic pictures only the lens with surfaces 5 and 6 is exchanged.
- The table was read by an AI from the text of the patent and traced before it was taken.
