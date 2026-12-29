# Projection television lens, 5 lenses, F/1, f = 86.5 mm

- lens: US4792217A/example-7
- source: US4792217A
- example: example 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.5
- f_number: 1.0
- half_field_deg: 31.5
- magnification: -0.1286
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Pioneer. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. Five lenses. The
third lens, or one of the middle lenses, is of glass and carries most of the power. The others are
plastic with aspheric surfaces, chosen so that warmth does not shift the focus. The table runs from
the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 806.49 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.28 | 8.08 | 1.492 | asphere |
| 2 | -952.5 | 11.258 | air | asphere |
| 3 | -64.718 | 5 | 1.492 | asphere |
| 4 | -95.381 | 22.033 | air | asphere |
| 5 | 67.375 | 32.992 | 1.519 |  |
| 6 | -162.768 | 17.436 | air |  |
| 7 | 7213.703 | 4.001 | 1.491 | asphere |
| 8 | -3011.732 | 34 | air | asphere |
| 9 | -34.408 | 3.2 | 1.491 | asphere |
| 10 | -36 | 5 | 1.433 | cooling liquid, asphere |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -1.426E-06 | 2.968E-10 | 3.034E-13 | -9.823E-17 |
| 2 | 0 | -9.874E-07 | 1.666E-09 | -4.104E-13 | 4.386E-17 |
| 3 | 0 | 7.703E-06 | -3.199E-09 | 7.223E-13 | -6.171E-17 |
| 4 | 0 | 6.818E-06 | -4.374E-09 | 1.381E-12 | -1.907E-16 |
| 7 | 0 | -2.303E-06 | -2.919E-09 | 2.047E-12 | -2.029E-16 |
| 8 | 0 | -1.246E-06 | -2.782E-09 | 2.158E-12 | -2.226E-16 |
| 9 | -1 | -4.679E-08 | -2.191E-09 | 1.305E-12 | -4.31E-16 |
| 10 | -0.9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.5 | mm | 0.346 | printed | example 7 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 7 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.21 | printed | example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
