# Zoom viewfinder, 0.4 to 1.04 times

- lens: US5581400A/embodiment-4
- source: US5581400A
- example: Numerical data, embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 29.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system with
low-hygroscopic organic material". It has 6 elements and 5 aspheric surfaces and shows the scene 0.4
to 1.04 times as large as the bare eye sees it.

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
- Half field: 29.85 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 29.85 | 10.4731 | 2.5589 | 0.8 |
| 2 | 18.58 | 2.6498 | 5.829 | 5.3531 |
| 3 | 11.53 | 2.5293 | 0.9866 | 10.3162 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4672 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 4.3097 | d2 | air | asphere |
| 3 | 6.8967 | 1.838 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 10.191 | d4 | air |  |
| 5 | 9.2564 | 3.16 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.9812 | d6 | air |  |
| 7 | -43.0721 | 19.47 | 1.5254 / 56.25 | element 4, asphere |
| 8 | -11.863 | 1 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 16.047 | 1.5254 / 56.25 | plate or prism, drawn straight |
| 11 | infinity | 1 | air |  |
| 12 | 46.229 | 7.2 | 1.5254 / 56.25 | element 5 |
| 13 | -244.705 | 1.3 | air |  |
| 14 | 15.9091 | 3.039 | 1.49241 / 57.66 | element 6, asphere |
| 15 | -27.6806 | 17.286 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.0844E-03 | 5.0237E-05 | -9.3916E-06 | 2.1804E-07 |
| 3 | 0 | 7.3203E-05 | -4.5235E-05 | 3.8861E-06 | -1.4219E-07 |
| 5 | 0 | -5.0796E-04 | 3.7689E-05 | -3.5484E-06 | 1.2772E-07 |
| 7 | 0 | -7.9767E-04 | 1.0149E-04 | -3.4151E-06 | 1.9633E-07 |
| 14 | 0 | -1.143E-04 | 1.3197E-06 | -3.3726E-08 | -4.3895E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Numerical data, embodiment 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.65 |  | 0.0065 | printed | Numerical data, embodiment 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.04 |  | 0.0104 | printed | Numerical data, embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the field angles 2 omega, but they are half fields: US5495367A prints the same
  front lenses and magnifications with 67.00, 44.12 and 28.24 degrees for the whole field, and
  embodiments 1 and 2 have the same field behind the eyepiece only this way.
- Calculated for an object at infinity: magnifications 0.403, 0.651, 1.045 in the positions 1 to 3;
  the light reaches the eye with -0.50 to -0.19 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The patent prints -0.5 diopter.
- The table was read by an AI from the text of the patent and traced before it was taken.
