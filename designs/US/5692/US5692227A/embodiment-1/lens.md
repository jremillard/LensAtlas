# Zoom viewfinder, 0.46 to 1.45 times

- lens: US5692227A/embodiment-1
- source: US5692227A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Viewfinder". It has 6
elements and 6 aspheric surfaces and shows the scene 0.46 to 1.45 times as large as the bare eye
sees it.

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
- Half field: 24.3 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d2 | d4 | d7 |
|---|---|---|---|---|
| 1 | 24.3 | 1.73 | 13.04 | 19.94 |
| 2 | 7.2 | 6.73 | 1.5 | 26.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.918 | 2.62 | 1.49176 / 57.4 | element 1, asphere |
| 2 | -22.886 | d2 | air | asphere |
| 3 | -8.132 | 1.5 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 11.136 | d4 | air |  |
| 5 | 17.699 | 2.62 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -7.768 | 1.5 | 1.58547 / 29.9 | element 4 |
| 7 | -8.891 | d7 | air | asphere |
| 8 | 13.931 | 3 | 1.49176 / 57.4 | element 5 |
| 9 | infinity | 3.8 | air |  |
| 10 | infinity | 25.5 | 1.49176 / 57.4 | prism that turns the picture upright, drawn straight |
| 11 | infinity | 2.2 | air |  |
| 12 | 39.666 | 3 | 1.49176 / 57.4 | element 6, asphere |
| 13 | -17.513 | 2 | air |  |
| 14 | infinity | 1 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 15 | infinity | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.2135E-05 | 0 | -1.4163E-08 |
| 2 | 0 | 7.1374E-05 | -7.0886E-07 | 0 |
| 3 | 0 | 8.209E-04 | -4.2802E-06 | 0 |
| 5 | 0 | -3.4547E-04 | -8.192E-06 | 0 |
| 7 | 0 | 7.2403E-05 | -6.3178E-06 | 0 |
| 12 | 0 | -2.8804E-05 | -1.2339E-06 | 1.4894E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.46 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.45 |  | 0.0145 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.463, 1.444 in the positions 1 to 2; the
  light reaches the eye with -0.99 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The first group moves sideways and along the axis to follow the camera lens for near objects.
- The light is meant to reach the eye with -1 diopter.
- The terms A4 of surfaces 2 and 3 are printed as 0.71374 x 10^-3 and 0.82090 x 10^-4. Used here
  with exchanged exponents: 0.71374 x 10^-4 and 0.82090 x 10^-3. As printed the light in the strong
  setting is 12 diopters off at the edge of the eye pupil. Exchanged, it is sharp to 0.05 diopters
  in both settings.
- The table was read by an AI from the text of the patent and traced before it was taken.
