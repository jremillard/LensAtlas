# Viewfinder, 0.4 times

- lens: US5495367A/embodiment-3-normal
- source: US5495367A
- example: Embodiment 3, setting normal in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 26.17
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus with a switch for panorama pictures: a lens is swung in between the picture
frame and the eyepiece and enlarges the cropped picture. This is the normal setting; it shows the
scene 0.4 times as large as the bare eye sees it.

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
- Half field: 26.17 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.417 | 1.916 | 1.49241 / 57.66 | element 1 |
| 2 | -2.131 | 0.764 | air | asphere |
| 3 | -6.5192 | 1 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -12.2346 | 0.936 | air |  |
| 5 | 7.6601 | 15.43 | 1.49241 / 57.66 | element 3 |
| 6 | infinity | 1 | air |  |
| 7 | 9.6155 | 16 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 10.776 | air |  |
| 9 | 17.7094 | 2.751 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -31.7125 | 16.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.6505E-02 | 1.4062E-03 | -4.6386E-04 | 1.6106E-04 |
| 3 | 0 | 7.6627E-03 | 1.5372E-04 | -3.6238E-04 | 4.4996E-05 |
| 9 | 0 | -3.4923E-05 | -2.4437E-06 | 9.4459E-08 | -1.0559E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.4 |  | 0.006 | printed | Embodiment 3, setting normal in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.396; the light reaches the eye with -0.45
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The numbering of the surfaces in the patent leaves out the two surfaces of the lens that is swung
  in for panorama pictures.
- The table was read by an AI from the text of the patent and traced before it was taken.
