# Viewfinder, 0.48 times

- lens: US5495365A/embodiment-2b
- source: US5495365A
- example: Embodiment 2b in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system". It has 5 elements
and 5 aspheric surfaces and shows the scene 0.48 times as large as the bare eye sees it.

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
- Half field: 24 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7151 | 3.5 | 1.49241 / 57.66 | element 1 |
| 2 | 6.9312 | 1.8287 | air | asphere |
| 3 | -2.1077 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -2.8843 | 0.2 | air | asphere |
| 5 | 4.5426 | 10 | 1.49241 / 57.66 | element 3, asphere |
| 6 | infinity | 0.5 | air |  |
| 7 | 7.7444 | 23.5 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 1.1459 | air |  |
| 9 | 11.7867 | 3.5 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -33.7225 | 16.8334 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 6.3168E-03 | -3.5206E-04 | -1.645E-04 |
| 3 | 0 | 1.4361E-02 | -3.8212E-03 | -1.8124E-04 |
| 4 | 0 | 7.5526E-03 | -1.1557E-03 | 6.8243E-05 |
| 5 | 0 | -4.3864E-04 | -2.5661E-04 | 1.0868E-05 |
| 9 | 0 | -1.1777E-04 | 2.0957E-06 | -4.0978E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.48 |  | 0.006 | printed | Embodiment 2b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.477; the light reaches the eye with -0.42
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- Panoramic pictures: the eyepiece is changed so that the picture looks 1.2 times as large. The
  ordinary setting is the lens 2a.
- The table gives P = 1 + K; K here is P - 1.
- The long blocks are the prisms that turn the picture upright, drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
