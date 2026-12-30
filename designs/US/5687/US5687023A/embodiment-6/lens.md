# Zoom viewfinder, 0.367 to 0.65244 times

- lens: US5687023A/embodiment-6
- source: US5687023A
- example: Embodiment 6 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 5 elements and 4 aspheric surfaces and shows the scene 0.367 to 0.65244 times as large as the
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
- Half field: 27.7 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 5.75925 | 0.68562 |
| 2 | 3.36932 | 2.39419 |
| 3 | 1.57688 | 4.67227 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.9326 | 1 | 1.5741 / 35.09 | element 1, asphere |
| 2 | 14.9774 | d2 | air |  |
| 3 | 6.7261 | 2.2 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -6.2735 | d4 | air |  |
| 5 | 46.3345 | 1 | 1.5741 / 35.09 | element 3 |
| 6 | 10.9134 | 9.4 | air |  |
| 7 | 7.8667 | 3 | 1.49108 / 57.57 | element 4, asphere |
| 8 | -19.1804 | 2.2 | air |  |
| 9 | infinity | 1.4 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 10 | infinity | 7.4 | air |  |
| 11 | infinity | 15.4 | 1.49108 / 57.57 | plate or prism, drawn straight |
| 12 | infinity | 1 | air |  |
| 13 | 18.86 | 2.8 | 1.49108 / 57.57 | element 5, asphere |
| 14 | -20.6 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 1 | -2.9167 | -1.7102E-06 |
| 3 | -5.2098 | -7.5185E-06 |
| 7 | -2.2 | 0 |
| 13 | -3.5 | -1.3E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.367 |  | 0.006 | printed | Embodiment 6 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.48933 |  | 0.006 | printed | Embodiment 6 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.65244 |  | 0.0065 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2H' = 4.0 for the pupil of the eye, 15 mm behind the last lens, and calls it a
  radius.
- Calculated for an object at infinity: magnifications 0.367, 0.489, 0.652 in the positions 1 to 3;
  the light reaches the eye with -1.01 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints an eyesight of -1.00 diopters, and the table gives the same.
- The k of the patent is 1 + K. The sag of three surfaces at a quarter of their radius is printed as
  a check, and it follows from the table with k = 1 + K.
- Surface 9 carries the reticle in the first picture. Two mirrors in the wide air spaces and a prism
  turn the picture upright; here the path is drawn straight.
- The term C8 of surface 3 is printed as +7.5185 x 10^-6. Used here with a minus sign: then the
  printed sag ratio (34) of 2.936 follows. As printed it is 2.950.
- The table was read by an AI from the text of the patent and traced before it was taken.
