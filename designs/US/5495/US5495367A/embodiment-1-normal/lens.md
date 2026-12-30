# Zoom viewfinder, 0.33 to 0.87 times

- lens: US5495367A/embodiment-1-normal
- source: US5495367A
- example: Embodiment 1, setting normal in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus with a switch for panorama pictures: a lens is swung in between the picture
frame and the eyepiece and enlarges the cropped picture. This is the normal setting; it shows the
scene 0.33 to 0.87 times as large as the bare eye sees it.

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
- Half field: 33.5 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.5 | 10.4731 | 2.5589 | 0.8 |
| 2 | 22.06 | 2.6498 | 5.829 | 5.3531 |
| 3 | 14.12 | 2.5293 | 0.9866 | 10.3162 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4672 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 4.3097 | d2 | air | asphere |
| 3 | 6.8967 | 1.838 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 10.191 | d4 | air |  |
| 5 | 9.2564 | 3.16 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.9812 | d6 | air |  |
| 7 | -40.3676 | 19.049 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -11.1181 | 1 | air |  |
| 9 | infinity | 15.7 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | 9.5 | air |  |
| 11 | 15.9091 | 3.039 | 1.49241 / 57.66 | element 5, asphere |
| 12 | -27.6806 | 18.786 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.0844E-03 | 5.0237E-05 | -9.3916E-06 | 2.1804E-07 |
| 3 | 0 | 7.3203E-05 | -4.5235E-05 | 3.8861E-06 | -1.4219E-07 |
| 5 | 0 | -5.0796E-04 | 3.7689E-05 | -3.5484E-06 | 1.2772E-07 |
| 7 | 0 | -1.0077E-03 | 6.3982E-05 | -5.926E-06 | 1.5121E-07 |
| 11 | 0 | -1.143E-04 | 1.3197E-06 | -3.3726E-08 | 4.3895E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.33 |  | 0.006 | printed | Embodiment 1, setting normal in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.54 |  | 0.006 | printed | Embodiment 1, setting normal in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.87 |  | 0.0087 | printed | Embodiment 1, setting normal in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.330, 0.540, 0.870 in the positions 1 to 3;
  the light reaches the eye with -0.46 to -0.24 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The numbering of the surfaces in the patent leaves out the two surfaces of the lens that is swung
  in for panorama pictures.
- The table was read by an AI from the text of the patent and traced before it was taken.
