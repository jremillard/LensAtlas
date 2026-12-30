# Telescope with image stabilizing, 8 elements, about 7.9×

- lens: US6198575B1/embodiment-2
- source: US6198575B1
- example: Embodiment 2, table 3, in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope or half of a binocular by Asahi from the patent "Optical system for observing device
having image-vibration compensation system": an objective, two prisms that turn the picture upright
(drawn unfolded as glass blocks) and an eyepiece. One lens of the objective part moves sideways to
steady the picture. The magnification is about 7.9×. It has 8 lens elements and 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 24.29.
- Half field: 3.1 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.873 | 3.5 | 1.5258 | element 1, asphere |
| 2 | -184.595 | 40.36 | air |  |
| 3 | 19.149 | 6 | 1.51633 / 64.1 | element 2 |
| 4 | -69.05 | 3.55 | 1.62004 / 36.3 | element 3 |
| 5 | 17.7 | 11.07 | air |  |
| 6 | infinity | 34 | 1.56883 / 56.3 | erecting prism, unfolded |
| 7 | infinity | 2 | air |  |
| 8 | infinity | 32 | 1.56883 / 56.3 | erecting prism, unfolded |
| 9 | infinity | 5.54 | air |  |
| 10 | 8.643 | 4 | 1.58547 / 29.9 | element 4, asphere |
| 11 | 7.471 | 12.25 | air |  |
| 12 | 23.936 | 6.77 | 1.49176 / 57.4 | element 5 |
| 13 | -10.075 | 0.7 | air | asphere |
| 14 | -11.19 | 2 | 1.58547 / 29.9 | element 6 |
| 15 | 25.294 | 0.2 | air |  |
| 16 | 24.157 | 6.2 | 1.49176 / 57.4 | element 7 |
| 17 | -15.26 | 0.5 | air |  |
| 18 | 22.703 | 3.5 | 1.60311 / 60.7 | element 8 |
| 19 | -75.123 | 0 | air |  |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.8E-07 | 6E-11 | 0 |
| 10 | 0 | -4.49E-06 | -6.07E-08 | -1.05E-08 |
| 13 | -1 | -4.6E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | vergence of the leaving light at the last surface |  | -1.02 | dpt | 0.02 | printed | table 3 in text.md |
| f_objective | focal length of the objective | surfaces 1 to 5 | 145.27 | mm | 0.581 | printed | condition table (reciprocal of the printed power), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the diameter of the eye ring (exit pupil), 3.08 mm. The entrance pupil diameter
  given here is that number times the magnification of 7.89.
- The table was read by an AI from the text of the patent and traced before it was taken.
