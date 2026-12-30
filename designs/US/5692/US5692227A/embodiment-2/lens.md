# Zoom viewfinder, 0.43 to 1.26 times

- lens: US5692227A/embodiment-2
- source: US5692227A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Viewfinder". It has 6
elements and 4 aspheric surfaces and shows the scene 0.43 to 1.26 times as large as the bare eye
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
- Half field: 26.4 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d2 | d6 |
|---|---|---|---|
| 1 | 26.4 | 16.69 | 12.98 |
| 2 | 8.2 | 1.5 | 28.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.962 | 1.5 | 1.49176 / 57.4 | element 1, asphere |
| 2 | 25.794 | d2 | air |  |
| 3 | 9.189 | 2.21 | 1.49176 / 57.4 | element 2 |
| 4 | -15.899 | 0.1 | air |  |
| 5 | -236.166 | 1.5 | 1.58547 / 29.9 | element 3 |
| 6 | 76.359 | d6 | air | asphere |
| 7 | -11.206 | 2 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -10.25 | 3.5 | air |  |
| 9 | 12.828 | 3 | 1.49176 / 57.4 | element 5 |
| 10 | infinity | 4 | air |  |
| 11 | infinity | 25.5 | 1.49176 / 57.4 | prism that turns the picture upright, drawn straight |
| 12 | infinity | 2.2 | air |  |
| 13 | 24.64 | 3 | 1.49176 / 57.4 | element 6, asphere |
| 14 | -23.481 | 2 | air |  |
| 15 | infinity | 1 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 16 | infinity | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.3451E-05 | -9.8545E-07 | 0 |
| 6 | 0 | 3.6936E-04 | 5.5412E-06 | 0 |
| 7 | 0 | -2.3437E-04 | -2.2299E-06 | 3.5539E-08 |
| 13 | 0 | -3.9681E-05 | -4.0186E-07 | 4.0393E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.43 |  | 0.006 | printed | Embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.26 |  | 0.0126 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.428, 1.258 in the positions 1 to 2; the
  light reaches the eye with -0.99 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The first group moves sideways and along the axis to follow the camera lens for near objects.
- The light is meant to reach the eye with -1 diopter.
- The index of the prism (surface 11) is printed as 1.49716. Used here: 1.49176, as for all other
  parts of the same plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
