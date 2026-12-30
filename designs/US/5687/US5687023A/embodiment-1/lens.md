# Zoom viewfinder, 0.35596 to 0.89108 times

- lens: US5687023A/embodiment-1
- source: US5687023A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 7 elements and 4 aspheric surfaces and shows the scene 0.35596 to 0.89108 times as large as the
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
- Half field: 26.45 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d6 |
|---|---|---|
| 1 | 10.05222 | 1.19782 |
| 2 | 4.95223 | 4.42122 |
| 3 | 1.72886 | 9.52122 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.058 | 1.1 | 1.5741 / 35.09 | element 1 |
| 2 | 11.519 | d2 | air | asphere |
| 3 | 12.589 | 2 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -18.448 | 1.1 | air |  |
| 5 | 31.968 | 2 | 1.49108 / 57.57 | element 3 |
| 6 | -10.4126 | d6 | air |  |
| 7 | -242.571 | 1.1 | 1.5741 / 35.09 | element 4 |
| 8 | 15.0998 | 10 | air |  |
| 9 | 8.983 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 10 | -48.433 | 3.46 | air |  |
| 11 | infinity | 0.7 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 12 | infinity | 7.2 | air |  |
| 13 | infinity | 16.9 | 1.49108 / 57.57 | element 6 |
| 14 | -24.638 | 1.2 | air |  |
| 15 | 24.03 | 5 | 1.49108 / 57.57 | element 7, asphere |
| 16 | -50.99 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | -5.65 | 1.2E-07 |
| 3 | -11.09 | -1.13E-06 |
| 9 | -2.2 | 0 |
| 15 | -0.76 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.35596 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.5632 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.89108 |  | 0.0089 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2H' = 4.0 for the pupil of the eye, 15 mm behind the last lens, and calls it a
  radius.
- Calculated for an object at infinity: magnifications 0.356, 0.563, 0.891 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints an eyesight of -1.00 diopters, and the table gives the same.
- The k of the patent is 1 + K. The sag of three surfaces at a quarter of their radius is printed as
  a check, and it follows from the table with k = 1 + K.
- Surface 11 carries the reticle in the first picture. Two mirrors in the wide air spaces and a
  prism turn the picture upright; here the path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
