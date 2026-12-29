# Projection television lens, 5 lenses, F/1, f = 86.17 mm

- lens: US4761063A/example-1
- source: US4761063A
- example: example 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.17
- f_number: 1.0
- half_field_deg: 31.5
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

- Object at a distance of 800.38 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.299 | 10 | 1.492 / 58.2 | asphere |
| 2 | 824.017 | 9.329 | air | asphere |
| 3 | 182.112 | 4 | 1.596 / 30.8 | asphere |
| 4 | 93.989 | 19.98 | air | asphere |
| 5 | 70.319 | 22.626 | 1.519 / 64.2 |  |
| 6 | -182.116 | 22.029 | air |  |
| 7 | 209.252 | 9.036 | 1.492 / 58.2 | asphere |
| 8 | -411.168 | 37 | air | asphere |
| 9 | -31.637 | 4 | 1.491 / 58.2 | asphere |
| 10 | -48 | 5 | 1.438 / 63.8 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 / 55 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.006 | -2.54E-07 | 1.788E-10 | -3.514E-14 | -2.178E-18 |
| 2 | 0 | 5.209E-07 | 9.383E-11 | -4.152E-14 | -1.987E-18 |
| 3 | 0 | -5.173E-07 | -3.61E-10 | 7.188E-14 | 2.12E-19 |
| 4 | 0 | -1.004E-06 | -3.91E-10 | 1.999E-13 | -2.112E-17 |
| 7 | 0 | -1.031E-07 | -1.391E-09 | 7.939E-13 | -8.641E-16 |
| 8 | 0 | 3.907E-07 | -1.024E-09 | 1.928E-13 | -4.734E-16 |
| 9 | -1 | 1.727E-07 | -2.407E-09 | 1.528E-12 | -6.997E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.17 | mm | 0.345 | printed | example 1 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.59 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The second asphere of the fourth lens is labelled r_6 in the table. It is surface 8, as in the
  other examples.
- The same lens is example 5 of US4792217A.
- The conic constant of surface 1 is garbled in the text ("-0.1006 x 10.000"). It is -1.006: with
  this value all rays meet within about 1 mm, with -0.1006 they spread over several mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.46 mm behind the phosphor.
- The magnification of 0.1298 is not printed here, but it is in US4792217A, which has example 1 as
  its example 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
