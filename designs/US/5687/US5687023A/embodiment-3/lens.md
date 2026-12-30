# Zoom viewfinder, 0.35242 to 0.88105 times

- lens: US5687023A/embodiment-3
- source: US5687023A
- example: Embodiment 3 in text.md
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
has 6 elements and 4 aspheric surfaces and shows the scene 0.35242 to 0.88105 times as large as the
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
| 1 | 9.40066 | 1.02507 |
| 2 | 4.4611 | 4.16856 |
| 3 | 1.35624 | 9.10831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.0197 | 1.2 | 1.5741 / 35.09 | element 1 |
| 2 | 11.6106 | d2 | air | asphere |
| 3 | 12.0565 | 2 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -17.2234 | 1 | air |  |
| 5 | 29.6358 | 2 | 1.49108 / 57.57 | element 3 |
| 6 | -10.6402 | d6 | air |  |
| 7 | -71.5287 | 1.2 | 1.5741 / 35.09 | element 4 |
| 8 | 17.2712 | 9.6 | air |  |
| 9 | 8.5564 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 10 | -31.3594 | 2.9 | air |  |
| 11 | infinity | 0.7 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 12 | infinity | 7.8 | air |  |
| 13 | infinity | 15.8 | 1.49108 / 57.57 | plate or prism, drawn straight |
| 14 | infinity | 1 | air |  |
| 15 | 18.62 | 2.4 | 1.49108 / 57.57 | element 6, asphere |
| 16 | -21 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | -5.5101 | -7.9849E-08 |
| 3 | -9.8231 | -1.1943E-06 |
| 9 | -2.2 | 0 |
| 15 | -3.25 | -1.8E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.35242 |  | 0.006 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.558 |  | 0.006 | printed | Embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.88105 |  | 0.0088 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2H' = 4.0 for the pupil of the eye, 15 mm behind the last lens, and calls it a
  radius.
- Calculated for an object at infinity: magnifications 0.352, 0.558, 0.881 in the positions 1 to 3;
  the light reaches the eye with -0.80 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints an eyesight of -0.80 diopters, and the table gives the same.
- The k of the patent is 1 + K. The sag of three surfaces at a quarter of their radius is printed as
  a check, and it follows from the table with k = 1 + K.
- Surface 12 carries the reticle in the first picture. Two mirrors in the wide air spaces and a
  prism turn the picture upright; here the path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
