# Projection television lens, 5 lenses, F/1, f = 86.48 mm

- lens: US4792217A/example-1
- source: US4792217A
- example: example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.48
- f_number: 1.0
- half_field_deg: 31.5
- magnification: -0.1298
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

- Object at a distance of 799.87 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.978 | 8.201 | 1.492 | asphere |
| 2 | -236.105 | 7.454 | air | asphere |
| 3 | 350.596 | 4.025 | 1.492 | asphere |
| 4 | 115.044 | 27.951 | air | asphere |
| 5 | 73.137 | 22.079 | 1.519 |  |
| 6 | -167.444 | 21.614 | air |  |
| 7 | 649.393 | 5.676 | 1.492 | asphere |
| 8 | -289.08 | 37 | air | asphere |
| 9 | -32.275 | 4 | 1.491 | asphere |
| 10 | -47 | 5 | 1.438 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.006 | -2.352E-07 | 1.149E-09 | -8.983E-14 | -9.505E-18 |
| 2 | 0 | 2.543E-06 | 4.002E-10 | 5.431E-14 | -1.737E-18 |
| 3 | 0 | 3.547E-06 | -1.991E-09 | 1.792E-13 | 9.17E-18 |
| 4 | 0 | 9.238E-07 | -1.173E-09 | 8.399E-14 | 1.865E-17 |
| 7 | 0 | -6.403E-07 | -5.174E-10 | -4.612E-13 | -2.548E-17 |
| 8 | 0 | -8.727E-08 | -2.87E-10 | -5.78E-13 | 6.474E-17 |
| 9 | -1 | 3.901E-07 | -3.167E-09 | 2.43E-12 | -9.255E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.48 | mm | 0.346 | printed | example 1 in text.md |
| magnification | magnification |  | -0.1298 |  | 0.000519 | printed | example 1 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.65 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The r^6 term of surface 3 is printed as +0.1991e-8. With a minus sign, as in the similar examples
  2 and 3, all rays meet at the picture; with a plus sign they miss it completely. So the minus sign
  is used.
- The conic constant of surface 1 is garbled in the text ("-0.1006 x 10.000"). It is -1.006: with
  this value all rays meet within about 1 mm, with -0.1006 they spread over several mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.5 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
