# Telescope with image stabilizing, 8 elements, about 8.1×

- lens: US6198575B1/embodiment-7
- source: US6198575B1
- example: Embodiment 7, table 13, in text.md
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
steady the picture. The magnification is about 8.1×. It has 8 lens elements and 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 24.43.
- Half field: 3.1 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.016 | 4 | 1.49176 / 57.4 | element 1 |
| 2 | -203.195 | 4 | air | asphere |
| 3 | 34.334 | 4.3 | 1.51633 / 64.1 | element 2 |
| 4 | 402.644 | 7.65 | air |  |
| 5 | 3000 | 3 | 1.68893 / 31.1 | element 3 |
| 6 | 33.12 | 29.67 | air |  |
| 7 | infinity | 34 | 1.56883 / 56.3 | erecting prism, unfolded |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 32 | 1.56883 / 56.3 | erecting prism, unfolded |
| 10 | infinity | 3.05 | air |  |
| 11 | 17.679 | 4 | 1.5258 | element 4 |
| 12 | 14.269 | 9.75 | air | asphere |
| 13 | 23.936 | 6.77 | 1.49176 / 57.4 | element 5 |
| 14 | -10.075 | 0.7 | air | asphere |
| 15 | -11.19 | 2 | 1.58547 / 29.9 | element 6 |
| 16 | 25.294 | 0.2 | air |  |
| 17 | 24.157 | 6.2 | 1.49176 / 57.4 | element 7 |
| 18 | -15.26 | 0.5 | air |  |
| 19 | 22.703 | 3.5 | 1.60311 / 60.7 | element 8 |
| 20 | -75.123 | 0 | air |  |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 3.48E-07 | -2.21E-11 |
| 12 | 0 | -1.06E-05 | -1.67E-06 |
| 14 | -1 | -4.6E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | vergence of the leaving light at the last surface |  | -1.02 | dpt | 0.02 | printed | table 13 in text.md |
| f_objective | focal length of the objective | surfaces 1 to 6 | 126.81 | mm | 0.507 | printed | condition table (reciprocal of the printed power), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the diameter of the eye ring (exit pupil), 3.03 mm. The entrance pupil diameter
  given here is that number times the magnification of 8.06.
- The table was read by an AI from the text of the patent and traced before it was taken.
