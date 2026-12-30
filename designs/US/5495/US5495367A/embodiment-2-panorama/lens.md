# Zoom viewfinder, 0.48 to 0.84 times

- lens: US5495367A/embodiment-2-panorama
- source: US5495367A
- example: Embodiment 2, setting panorama in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.135
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus with a switch for panorama pictures: a lens is swung in between the picture
frame and the eyepiece and enlarges the cropped picture. This is the panorama setting; it shows the
scene 0.48 to 0.84 times as large as the bare eye sees it.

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
- Half field: 24.135 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 24.135 | 5.7683 | 3.7746 | 1.649 |
| 2 | 18.68 | 2.9547 | 3.8586 | 4.379 |
| 3 | 14.355 | 2.7517 | 1.2986 | 7.142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.3716 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 4.6354 | d2 | air | asphere |
| 3 | 6.0135 | 1.93 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 8.2419 | d4 | air |  |
| 5 | 9.2421 | 4.17 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -8.7954 | d6 | air |  |
| 7 | -57.7437 | 19.117 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -11.414 | 1 | air |  |
| 9 | infinity | 15.7 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | 1 | air |  |
| 11 | 37.1421 | 7.164 | 1.49241 / 57.66 | element 5 |
| 12 | -668.87 | 1.3 | air |  |
| 13 | 16.1915 | 3.084 | 1.49241 / 57.66 | element 6, asphere |
| 14 | -26.818 | 17.585 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.2278E-04 | 5.9529E-05 | -9.4173E-06 | 3.583E-07 |
| 3 | 0 | -2.8665E-04 | -2.216E-05 | 3.0713E-06 | -1.8195E-07 |
| 5 | 0 | -5.6115E-04 | 2.7989E-05 | -4.187E-06 | 2.1742E-07 |
| 7 | 0 | -7.2959E-04 | 3.2376E-05 | -4.4169E-06 | 2.0773E-07 |
| 13 | 0 | -9.4239E-05 | 1.1543E-06 | -2.7038E-08 | 2.254E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.48 |  | 0.006 | printed | Embodiment 2, setting panorama in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.64 |  | 0.0064 | printed | Embodiment 2, setting panorama in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.84 |  | 0.0084 | printed | Embodiment 2, setting panorama in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.479, 0.635, 0.839 in the positions 1 to 3;
  the light reaches the eye with -0.50 to -0.34 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- For panorama pictures one more lens stands between the prisms and the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
