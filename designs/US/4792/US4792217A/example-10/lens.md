# Projection television lens, 5 lenses, F/1, f = 89.6 mm

- lens: US4792217A/example-10
- source: US4792217A
- example: example 10, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.6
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

- Object at a distance of 806.95 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.915 | 8.306 | 1.492 | asphere |
| 2 | 508.348 | 10.991 | air | asphere |
| 3 | -105.561 | 4.071 | 1.492 | asphere |
| 4 | -237.233 | 11.387 | air | asphere |
| 5 | 74.461 | 30.878 | 1.519 |  |
| 6 | -209.527 | 26.303 | air |  |
| 7 | -858.553 | 6.864 | 1.491 | asphere |
| 8 | -119.865 | 36 | air | asphere |
| 9 | -49.895 | 3.2 | 1.491 | asphere |
| 10 | -65 | 5 | 1.433 | cooling liquid |
| 11 | infinity | 13 | 1.542 | tube glass |
| 12 | -200 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.215 | -9.028E-07 | 4.253E-10 | 4.999E-13 | -1.635E-16 |
| 2 | 0 | -8.564E-07 | 2.115E-09 | -3.435E-13 | 2.973E-17 |
| 3 | 0 | 7.618E-06 | -3.053E-09 | 7.099E-13 | -8.882E-17 |
| 4 | 0 | 7.405E-06 | -4.443E-09 | 1.42E-12 | -2.374E-16 |
| 7 | 0 | -2.356E-06 | 2.064E-10 | -2.734E-12 | 1.421E-15 |
| 8 | 0 | -1.427E-06 | 3.364E-10 | -2.284E-12 | 1.258E-15 |
| 9 | -1 | 5.507E-07 | -6.47E-10 | 4.777E-13 | -9.715E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.6 | mm | 3.37 | printed | example 10 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 10 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.16 | printed | example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The printed focal length is the one with a flat inside of the tube glass (89.615 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- A10 of surface 9: the text of the patent labels it Z10.
