# Zoom viewfinder, 0.40441 to 0.71896 times

- lens: US5687023A/embodiment-8
- source: US5687023A
- example: Embodiment 8 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 5 elements and 4 aspheric surfaces and shows the scene 0.40441 to 0.71896 times as large as the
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
- Half field: 27.75 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 5.9881 | 1.0148 |
| 2 | 3.31974 | 3.01353 |
| 3 | 1.31847 | 5.67851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.5048 | 1 | 1.5741 / 35.09 | element 1, asphere |
| 2 | 18.3451 | d2 | air |  |
| 3 | 7.6866 | 2.2 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -7.2782 | d4 | air |  |
| 5 | 35.6906 | 1 | 1.5741 / 35.09 | element 3 |
| 6 | 11.1979 | 10.4 | air |  |
| 7 | 9.4002 | 3.2 | 1.49108 / 57.57 | element 4, asphere |
| 8 | -20.018 | 3.4 | air |  |
| 9 | infinity | 1.2 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 10 | infinity | 8.4 | air |  |
| 11 | infinity | 16.2 | 1.49108 / 57.57 | plate or prism, drawn straight |
| 12 | infinity | 1 | air |  |
| 13 | 19.205 | 2.8 | 1.49108 / 57.57 | element 5, asphere |
| 14 | -24.5 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 1 | -2.8503 | -1.2087E-06 |
| 3 | -5.1067 | -2.5825E-06 |
| 7 | -2.2 | 0 |
| 13 | -2.7 | -1E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.40441 |  | 0.006 | printed | Embodiment 8 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.53922 |  | 0.006 | printed | Embodiment 8 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.71896 |  | 0.0072 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2H' = 4.0 for the pupil of the eye, 15 mm behind the last lens, and calls it a
  radius.
- Calculated for an object at infinity: magnifications 0.404, 0.539, 0.719 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints an eyesight of -1.00 diopters, and the table gives the same.
- The k of the patent is 1 + K. The sag of three surfaces at a quarter of their radius is printed as
  a check, and it follows from the table with k = 1 + K.
- Surface 9 carries the reticle in the first picture. Two mirrors in the wide air spaces and a prism
  turn the picture upright; here the path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
