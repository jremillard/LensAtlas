# Viewfinder, 0.48 times

- lens: US5495365A/embodiment-1b
- source: US5495365A
- example: Embodiment 1b in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system". It has 6 elements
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
- Half field: 23.5 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4966 | 2.5 | 1.49241 / 57.66 | element 1 |
| 2 | 32.0217 | 2.7303 | air | asphere |
| 3 | -2.5989 | 3.5 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -4.3652 | 0.4645 | air | asphere |
| 5 | 4.937 | 14 | 1.49241 / 57.66 | element 3, asphere |
| 6 | infinity | 0.5 | air |  |
| 7 | 119.7271 | 20 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 2.6682 | air |  |
| 9 | 18.781 | 3.5 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -21.7183 | 0.2 | air |  |
| 11 | 18.1996 | 2 | 1.49241 / 57.66 | element 6 |
| 12 | 26.2175 | 15.9893 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.1661E-03 | -4.7391E-03 | 1.9852E-03 |
| 3 | 0 | 1.0352E-02 | -1.6926E-03 | -3.925E-04 |
| 4 | 0 | -4.0649E-04 | 4.749E-05 | -1.3164E-05 |
| 5 | 0 | -2.6774E-03 | 6.7891E-05 | -3.4017E-06 |
| 9 | 0 | -6.2557E-05 | 1.9878E-07 | -6.0456E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.48 |  | 0.006 | printed | Embodiment 1b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.479; the light reaches the eye with -0.42
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- Panoramic pictures: the eyepiece is changed so that the picture looks 1.2 times as large. The
  ordinary setting is the lens 1a.
- The table gives P = 1 + K; K here is P - 1.
- The long blocks are the prisms that turn the picture upright, drawn straight.
- The radius of surface 10 is printed as 21.7183. Used here: -21.7183, as in the same lens of the
  ordinary setting. Then the magnification is 0.48 as printed; as printed it would be 0.26 and the
  light would leave with -26 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
