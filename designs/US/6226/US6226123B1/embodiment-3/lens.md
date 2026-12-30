# Binoculars with a steady picture, 10 times, 9 elements

- lens: US6226123B1/embodiment-3
- source: US6226123B1
- example: Embodiment 3, Table 5 in text.md
- type: binoculars
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of binoculars by Asahi (Pentax) from the patent "Optical system for observing
equipment having image-vibration compensation system". It enlarges 10.1 times (calculated); the
focal length of the objective is 133.3 mm.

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
  of 20 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.706 | 3.84 | 1.51602 / 56.8 | element 1 |
| 2 | -35.76 | 1.44 | 1.61293 / 37 | element 2 |
| 3 | -157.235 | 27 | air |  |
| 4 | 300 | 2 | 1.5258 / 56.3 | element 3 |
| 5 | 31.172 | 3 | air | asphere |
| 6 | 50 | 3 | 1.5258 / 56.3 | element 4, asphere |
| 7 | 313.013 | 17.96 | air |  |
| 8 | infinity | 34 | 1.56883 / 56.3 | prism, drawn straight |
| 9 | infinity | 4.5 | air |  |
| 10 | infinity | 32 | 1.56883 / 56.3 | prism, drawn straight |
| 11 | infinity | 5.8 | air |  |
| 12 | -93.62 | 4 | 1.49176 / 57.4 | element 5 |
| 13 | 93.62 | 14.83 | air | asphere |
| 14 | 23.936 | 6.77 | 1.49176 / 57.4 | element 6 |
| 15 | -10.075 | 0.7 | air | asphere |
| 16 | -11.19 | 2 | 1.58547 / 29.9 | element 7 |
| 17 | 25.294 | 0.2 | air |  |
| 18 | 24.157 | 6.2 | 1.49176 / 57.4 | element 8 |
| 19 | -15.26 | 0.5 | air |  |
| 20 | 22.703 | 3.5 | 1.60311 / 60.7 | element 9 |
| 21 | -75.123 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -1.5E-06 |
| 6 | 0 | -3E-07 |
| 13 | 0 | -1.2E-05 |
| 15 | -1 | -4.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_ratio | focal length of the objective divided by the focal length of its first group |  | 1.53 |  | 0.01 | printed | Table 7 in text.md, condition (2) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 9.936; the light reaches the eye with -1.04
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight, as in the table. The printed picture shows upright through them;
  the calculated magnification has a minus sign.
- The binoculars keep the picture still when the hands shake: the third lens moves across the axis.
  The table shows the middle position.
- The printed ratio d12/f0 of 0.253 does not follow from the table: 27/133.26 is 0.203. The value
  0.253 belongs to a focal length of 106.6, the one of the first two embodiments. The printed ratio
  f0/f1 of 1.53 does follow, and the eyepiece shows the picture at the same -1 dioptre as in the
  other two embodiments.
- The Abbe number of surface 6 is printed as 0.0; 56.3 is used, the one of the same
  plastic in the third lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
