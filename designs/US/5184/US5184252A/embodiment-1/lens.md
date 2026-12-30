# Viewfinder with a picture inside and a long prism, 4 elements, 0.4 times

- lens: US5184252A/embodiment-1
- source: US5184252A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system". It has 4 elements
and 2 aspheric surfaces and shows the scene 0.4 times as large as the bare eye sees it.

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
- Half field: 28.4 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2297 | 5 | 1.49216 / 57.5 | element 1 |
| 2 | -6.2222 | 2.6112 | air | asphere |
| 3 | -5.0366 | 1.5251 | 1.49216 / 57.5 | element 2 |
| 4 | -6.9649 | 3.1154 | air |  |
| 5 | 24.4797 | 36 | 1.49216 / 57.5 | element 3 |
| 6 | -16.7387 | 0.2 | air |  |
| 7 | 7.018 | 1.8177 | 1.49216 / 57.5 | element 4, asphere |
| 8 | 7.8069 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.2494E-03 | 2.1459E-05 | -5.9617E-07 | 1.1124E-08 |
| 7 | 0 | -1.2701E-04 | 3.1781E-07 | -1.1557E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.4 |  | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.397; the light reaches the eye with -0.50
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The patent prints the distance to the pupil of the eye, 15 mm. The prism (surfaces 5 and 6) turns
  the picture upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
