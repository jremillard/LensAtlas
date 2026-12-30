# Zoom viewfinder, 0.4 to 1.4 times

- lens: US5757543A/embodiment-4
- source: US5757543A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co. Ltd. from the patent "Keplerian variable magnification
finder". It has 5 elements and 8 aspheric surfaces and shows the scene 0.4 to 1.4 times as large as
the bare eye sees it.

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
- Half field: 25.2 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.2 | 10.638 | 7.741 | 3.145 |
| 2 | 13.35 | 2.517 | 8.347 | 10.659 |
| 3 | 7 | 0.8 | 0.8 | 19.924 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.75 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 7.558 | d2 | air | asphere |
| 3 | 5.586 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 11.055 | d4 | air | asphere |
| 5 | 6.322 | 2.6 | 1.49241 / 57.66 | element 3, asphere |
| 6 | 34.797 | d6 | air | asphere |
| 7 | infinity | 13 | 1.5254 / 56.25 | plate or prism, drawn straight |
| 8 | infinity | 1 | air |  |
| 9 | 12.547 | 29.5 | 1.5254 / 56.25 | element 4 |
| 10 | infinity | 1.45 | air |  |
| 11 | 11.25 | 3.5 | 1.49241 / 57.66 | element 5, asphere |
| 12 | -114.826 | 17 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.6248 | -9.8688E-04 | 5.7129E-05 | -1.6783E-06 |
| 2 | 0 | -1.3517E-03 | 6.8553E-05 | -3.0827E-06 |
| 3 | -0.1699 | 5.1147E-04 | -1.5145E-05 | 8.0498E-07 |
| 4 | 0.1162 | 1.3422E-03 | 0 | 0 |
| 5 | 0 | 6.6135E-04 | 7.793E-05 | -2.3319E-06 |
| 6 | 5.5487 | 1.5478E-03 | 1.3386E-04 | 7.8036E-07 |
| 11 | 0 | 3.7484E-04 | -8.2819E-06 | 3.7655E-07 |
| 12 | 1.3517 | 6.1859E-04 | -1.4918E-05 | 7.417E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.75 |  | 0.0075 | printed | Embodiment 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.4 |  | 0.014 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.400, 0.748, 1.400 in the positions 1 to 3;
  the light reaches the eye with -0.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
