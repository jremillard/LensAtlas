# Whole binocular of 5.9 times with a wide-angle eyepiece, one aspheric plastic lens

- lens: US5850311A/embodiment-2
- source: US5850311A
- example: Embodiment 2, in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a small binocular, by Olympus: a cemented objective, two erecting prisms and a
wide-angle eyepiece with an apparent field of about 60 degrees. The first lens of the eyepiece is a
plastic meniscus with one aspheric surface. The next one is a cemented doublet that is hollow on the
side of the objective. The prisms are drawn as straight glass blocks. From the patent "Eyepiece
system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 25 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.4845 | 2.8235 | 1.57135 / 52.96 |  |
| 2 | -24.2702 | 1 | 1.62004 / 36.26 |  |
| 3 | -287.2865 | 6.5689 | air |  |
| 4 | infinity | 49.5235 | 1.51633 / 64.15 | erecting prism, unfolded |
| 5 | infinity | 0.6 | air |  |
| 6 | infinity | 29.5403 | 1.64769 / 33.80 | erecting prism, unfolded |
| 7 | infinity | 8.5 | air |  |
| 8 | -15.3686 | 2.0677 | 1.49241 / 57.66 | asphere |
| 9 | -10.101 | 0.2 | air |  |
| 10 | -48.0601 | 1 | 1.84666 / 23.78 |  |
| 11 | 14.6216 | 7.3598 | 1.60311 / 60.68 |  |
| 12 | -14.6216 | 0.2 | air |  |
| 13 | 13.4666 | 4.831 | 1.72916 / 54.68 |  |
| 14 | -305.5387 | 10.5 | air |  |
| 15 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.6075E-04 | 4.346E-06 | -7.1325E-08 | 6.0172E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, f_0/f_E | 5.95 |  | 0.02 | printed | ratio printed below the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | 0 | 1/m | 1.2 | printed | text: an eyepiece for the eye, so the light leaves nearly parallel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two ratios of focal lengths. f_0/f_E, objective to eyepiece, is 5.95 printed and
  5.955 calculated. f_123/f_E is 3.12 printed and 3.124 calculated. So the table is right.
- The light leaves with -1.00 dioptres.
- The patent asks for a wide apparent field of 60 degrees or more, but prints no field for this
  embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
