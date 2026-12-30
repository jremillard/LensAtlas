# Telescope with a zoom eyepiece, 20 to 60 times

- lens: US6384984B1/example-3
- source: US6384984B1
- example: Example 3, table 3, in text.md
- type: telescope
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A small telescope for looking at things on the ground, by Asahi Kogaku (Pentax), with an eyepiece
whose focal length changes by a factor of three. An objective of three lenses, two prisms that turn
the picture upright, and then the eyepiece with two groups that move in opposite directions. From
the patent "Eyepiece variable focal length optics".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 50 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|
| 1 | 1 | 51.208 | 25.55 | 40.684 | 15 |
| 2 | 0.6 | 44.696 | 55.102 | 17.639 | 14.5 |
| 3 | 0.5 | 42.568 | 73.882 | 1 | 20.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.4 | 16.7 | 1.49700 / 81.6 |  |
| 2 | -198.4 | 2.4 | air |  |
| 3 | -198.4 | 6 | 1.67003 / 47.3 |  |
| 4 | -1583.3 | 218.8 | air |  |
| 5 | -171.7 | 2.6 | 1.51680 / 64.2 |  |
| 6 | -243.9 | 78 | air |  |
| 7 | infinity | 47.6 | 1.51680 / 64.2 |  |
| 8 | infinity | 7 | air |  |
| 9 | infinity | 53.6 | 1.51680 / 64.2 |  |
| 10 | infinity | d10 | air |  |
| 11 | -18.24 | 6 | 1.84666 / 23.8 |  |
| 12 | -13.5 | 2.5 | 1.58913 / 61.2 |  |
| 13 | 59.835 | d13 | air |  |
| 14 | 247.834 | 6.466 | 1.69680 / 55.5 |  |
| 15 | -54.858 | 0.3 | air |  |
| 16 | 47.206 | 14.546 | 1.58913 / 61.2 |  |
| 17 | -32.5 | 2.3 | 1.84666 / 23.8 |  |
| 18 | -75.809 | d18 | air |  |
| 19 | 22.906 | 5 | 1.62041 / 60.3 |  |
| 20 | 33.3 | d20 | air |  |
| 21 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| objective_f | focal length of the objective, surfaces 1 to 6 |  | 500 | mm | 2 | printed | head of the table |
| eyepiece_f_1 | focal length of the eyepiece, surfaces 11 to 20 | position 1 | 24.4 | mm | 0.1 | printed | head of the table |
| eyepiece_f_2 | focal length of the eyepiece, surfaces 11 to 20 | position 2 | 11.9 | mm | 0.1 | printed | head of the table |
| eyepiece_f_3 | focal length of the eyepiece, surfaces 11 to 20 | position 3 | 8.3 | mm | 0.1 | printed | head of the table |
| gamma_1 | angular magnification, absolute value | position 1, small angles | 20.5 |  | 0.205 | printed | focal lengths in the head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 42 |  | 0.42 | printed | focal lengths in the head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles | 60.2 |  | 0.602 | printed | focal lengths in the head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.2 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the text gives no size. The plots mark the size of the exit pupil, and were not looked
  at.
- Field: the half angle is that of the scene. The patent prints an apparent half field of 19.8,
  23.1, 29.8 degrees at the eye.
- The magnification of the telescope is not printed. The values here are the printed focal length of
  the objective, 500 mm, divided by the printed focal lengths of the eyepiece.
- A field stop is 14.35 mm in front of surface 14, inside the picture that the first group of the
  eyepiece makes.
- The two prisms are listed as plane blocks of glass, so the light path is drawn straight.
- Misprint: the table prints 22.550 for d13 at the weakest magnification. With 25.550 the focal
  length of the eyepiece is right, and the three changing spaces have the same sum at every
  position, as they must.
- The table was read by an AI from the text of the patent and traced before it was taken.
