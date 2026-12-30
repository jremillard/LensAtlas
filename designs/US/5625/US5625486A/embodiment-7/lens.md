# Viewfinder, 0.5 times

- lens: US5625486A/embodiment-7
- source: US5625486A
- example: Embodiment 7 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type viewfinder optical
system". It has 9 elements and 2 aspheric surfaces and shows the scene 0.5 times as large as the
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
| 3 | infinity | 2 | air |  |
| 4 | -2.9648 | 2 | 1.713 / 53.84 | element 3 |
| 5 | -4.7366 | 0.2 | air |  |
| 6 | 27.3764 | 4 | 1.58313 / 59.36 | element 4 |
| 7 | -7.0221 | 0.2 | air | asphere |
| 8 | 10.676 | 2.8 | 1.48749 / 70.2 | element 5 |
| 9 | 9.1763 | 2 | air |  |
| 10 | infinity | 10.785 | air | intermediate picture, frame |
| 11 | 24.8497 | 3 | 1.72 / 50.25 | element 6 |
| 12 | 224.981 | 2 | air |  |
| 13 | -137.4614 | 23.844 | 1.72 / 50.25 | element 7 |
| 14 | -16.4746 | 1 | 1.59551 / 39.21 | element 8 |
| 15 | 9.4942 | 4 | 1.804 / 46.57 | element 9 |
| 16 | -42.1487 | 15.6 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0904 | 3.4081E-04 | 4.5836E-06 | 1.1858E-08 | 1.0706E-09 |
| 16 | -1.714 | 5.7E-05 | 2.1186E-08 | -2.749E-09 | 4.9416E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.499; the light reaches the eye with -0.51
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight; their mirror surfaces turn the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
