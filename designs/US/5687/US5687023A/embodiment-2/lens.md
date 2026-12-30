# Zoom viewfinder, 0.35015 to 0.87538 times

- lens: US5687023A/embodiment-2
- source: US5687023A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 6 elements and 4 aspheric surfaces and shows the scene 0.35015 to 0.87538 times as large as the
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
- Half field: 26.55 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d6 |
|---|---|---|
| 1 | 9.52524 | 1.29955 |
| 2 | 4.63879 | 4.38635 |
| 3 | 1.55084 | 9.26303 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.673 | 1 | 1.5741 / 35.09 | element 1 |
| 2 | 11.3335 | d2 | air | asphere |
| 3 | 11.9921 | 1.8 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -21.0232 | 1 | air |  |
| 5 | 31.9696 | 1.8 | 1.49108 / 57.57 | element 3 |
| 6 | -9.2346 | d6 | air |  |
| 7 | -72.0388 | 1 | 1.5741 / 35.09 | element 4 |
| 8 | 17.1188 | 9.6 | air |  |
| 9 | 8.4153 | 2.8 | 1.49108 / 57.57 | element 5, asphere |
| 10 | -31.0491 | 2.9 | air |  |
| 11 | infinity | 0.7 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 12 | infinity | 7.8 | air |  |
| 13 | infinity | 15.8 | 1.49108 / 57.57 | plate or prism, drawn straight |
| 14 | infinity | 0.6 | air |  |
| 15 | 18.262 | 2.3 | 1.49108 / 57.57 | element 6, asphere |
| 16 | -20.5 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | -5.6337 | 7.2093E-09 |
| 3 | -11.6427 | -1.9093E-06 |
| 9 | -2.2 | 0 |
| 15 | -3.3 | -2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.35015 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.55374 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.87538 |  | 0.0088 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2H' = 4.0 for the pupil of the eye, 15 mm behind the last lens, and calls it a
  radius.
- Calculated for an object at infinity: magnifications 0.350, 0.554, 0.875 in the positions 1 to 3;
  the light reaches the eye with -0.80 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints an eyesight of -0.80 diopters, and the table gives the same.
- The k of the patent is 1 + K. The sag of three surfaces at a quarter of their radius is printed as
  a check, and it follows from the table with k = 1 + K.
- Surface 12 carries the reticle in the first picture. Two mirrors in the wide air spaces and a
  prism turn the picture upright; here the path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
