# Viewfinder with a picture inside and a prism, 4 elements

- lens: US4926201A/embodiment-1
- source: US4926201A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Minolta Camera Kabushiki Kaisha from the patent "Finder optical system". It has 4
elements and 2 aspheric surfaces and shows the scene 1.07 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses epsilon = 1 + K for the conic constant.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.783 | 1.5 | 1.584 / 31 | element 1 |
| 2 | 80.89 | 0.8 | air |  |
| 3 | 17.939 | 3.5 | 1.4914 / 57.8 | element 2 |
| 4 | -10.519 | 32.672 | air | asphere |
| 5 | 15.393 | 3 | 1.4914 / 57.8 | element 3 |
| 6 | infinity | 2.2 | air |  |
| 7 | infinity | 40.64 | 1.8052 / 25.43 | plate or prism, drawn straight |
| 8 | infinity | 1 | air |  |
| 9 | 28.872 | 2.3 | 1.4914 / 57.8 | element 4, asphere |
| 10 | -24.394 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.65E-04 | 1.46E-06 | 5.76E-09 |
| 9 | -7.2 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fe | focal length of the eyepiece, surfaces 9 and 10 |  | 27.296 | mm | 0.02 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 1.071; the light reaches the eye with -1.00
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The patent names the second asphere coefficient of surface 4 "L_2"; read as C_2.
- The table was read by an AI from the text of the patent and traced before it was taken.
