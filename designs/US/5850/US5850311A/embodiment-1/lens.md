# Whole binocular of 6.0 times with a wide-angle eyepiece, one aspheric plastic lens

- lens: US5850311A/embodiment-1
- source: US5850311A
- example: Embodiment 1, in text.md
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
| 1 | 37.3688 | 2.719 | 1.56883 / 56.33 |  |
| 2 | -23.8044 | 1 | 1.62004 / 36.26 |  |
| 3 | -236.9744 | 13.0913 | air |  |
| 4 | infinity | 21.07 | 1.56883 / 56.33 | erecting prism, unfolded |
| 5 | infinity | 0.6 | air |  |
| 6 | infinity | 40.69 | 1.51633 / 64.15 | erecting prism, unfolded |
| 7 | infinity | 10.4493 | air |  |
| 8 | -14.9622 | 2.7 | 1.49241 / 57.66 | asphere |
| 9 | -10.4941 | 0.2 | air |  |
| 10 | -52.502 | 2.1019 | 1.84666 / 23.78 |  |
| 11 | 13.1319 | 6.9488 | 1.61800 / 63.39 |  |
| 12 | -14.1389 | 0.2 | air |  |
| 13 | 12.4218 | 4.5297 | 1.71300 / 53.84 |  |
| 14 | 310.2405 | 10.6079 | air |  |
| 15 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -8.0346E-05 | -2.2511E-06 | 3.5315E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, f_0/f_E | 6 |  | 0.02 | printed | ratio printed below the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | 0 | 1/m | 1.2 | printed | text: an eyepiece for the eye, so the light leaves nearly parallel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two ratios of focal lengths. f_0/f_E, objective to eyepiece, is 6 printed and
  5.999 calculated. f_123/f_E is 3.02 printed and 3.024 calculated. So the table is right.
- The light leaves with -1.00 dioptres.
- The patent asks for a wide apparent field of 60 degrees or more, but prints no field for this
  embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
