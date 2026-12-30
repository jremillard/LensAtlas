# Binoculars with a steady picture, 8 times, 10 elements

- lens: US6226123B1/embodiment-2
- source: US6226123B1
- example: Embodiment 2, Table 3 in text.md
- type: binoculars
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of binoculars by Asahi (Pentax) from the patent "Optical system for observing
equipment having image-vibration compensation system". It enlarges 8.1 times (calculated); the focal
length of the objective is 106.6 mm.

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
| 1 | 74.558 | 5.76 | 1.51633 / 64.1 | element 1 |
| 2 | -53.64 | 2.16 | 1.60342 / 38 | element 2 |
| 3 | -235.853 | 19 | air |  |
| 4 | -271.26 | 3.6 | 1.6968 / 55.5 | element 3 |
| 5 | -54.564 | 2.4 | 1.57135 / 53 | element 4 |
| 6 | 65.5 | 6 | air |  |
| 7 | 50 | 4.2 | 1.49176 / 57.4 | element 5, asphere |
| 8 | -390.413 | 20 | air |  |
| 9 | infinity | 34 | 1.56883 / 56.3 | prism, drawn straight |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 32 | 1.56883 / 56.3 | prism, drawn straight |
| 12 | infinity | 5.8 | air |  |
| 13 | -93.62 | 4 | 1.49176 / 57.4 | element 6 |
| 14 | 93.62 | 14.83 | air | asphere |
| 15 | 23.936 | 6.77 | 1.49176 / 57.4 | element 7 |
| 16 | -10.075 | 0.7 | air | asphere |
| 17 | -11.19 | 2 | 1.58547 / 29.9 | element 8 |
| 18 | 25.294 | 0.2 | air |  |
| 19 | 24.157 | 6.2 | 1.49176 / 57.4 | element 9 |
| 20 | -15.26 | 0.5 | air |  |
| 21 | 22.703 | 3.5 | 1.60311 / 60.7 | element 10 |
| 22 | -75.123 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -8.2E-07 |
| 14 | 0 | -1.2E-05 |
| 16 | -1 | -4.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_ratio | focal length of the objective divided by the focal length of its first group |  | 0.83 |  | 0.01 | printed | Table 7 in text.md, condition (2) |
| spacing_ratio | distance behind the first group divided by the focal length of the objective |  | 0.178 |  | 0.005 | printed | Table 7 in text.md, condition (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 7.951; the light reaches the eye with -0.97
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The prisms are drawn straight, as in the table. The printed picture shows upright through them;
  the calculated magnification has a minus sign.
- The binoculars keep the picture still when the hands shake: the lens L5 moves across the axis. The
  table shows the middle position.
- The table was read by an AI from the text of the patent and traced before it was taken.
