# Viewfinder, 0.5 times

- lens: US5625486A/embodiment-8
- source: US5625486A
- example: Embodiment 8 in text.md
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
| 1 | 10.3776 | 20.662 | 1.92286 / 21.29 | element 1 |
| 2 | -5.9498 | 0.5 | air | asphere |
| 3 | infinity | 2 | air | intermediate picture, frame |
| 4 | 12.8565 | 3 | 1.4645 / 65.94 | element 2 |
| 5 | 113.6426 | 2 | air |  |
| 6 | infinity | 24.363 | 1.713 / 53.84 | element 3 |
| 7 | 10.8588 | 4.5 | 1.874 / 35.26 | element 4 |
| 8 | -28.1133 | 15.6 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.1558 | 1.4333E-03 | -1.4895E-05 | -4.6418E-07 | -1.4312E-09 |
| 8 | -6.2718 | 3.8118E-05 | 4.5504E-07 | 3.4612E-09 | -2.0531E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Embodiment 8 in text.md |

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
