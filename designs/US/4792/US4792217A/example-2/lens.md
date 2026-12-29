# Projection television lens, 5 lenses, F/1, f = 86.55 mm

- lens: US4792217A/example-2
- source: US4792217A
- example: example 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.55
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

- Object at a distance of 799.83 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.29 | 6.172 | 1.492 | asphere |
| 2 | 6004.854 | 7.702 | air | asphere |
| 3 | 264.554 | 3.744 | 1.492 | asphere |
| 4 | 158.424 | 27.404 | air | asphere |
| 5 | 72.747 | 22.464 | 1.519 |  |
| 6 | -184.443 | 23.434 | air |  |
| 7 | 241.552 | 6.08 | 1.492 | asphere |
| 8 | -925.455 | 37 | air | asphere |
| 9 | -32.954 | 4 | 1.491 | asphere |
| 10 | -47 | 5 | 1.438 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.006 | -3.284E-07 | 3.709E-10 | -8.905E-14 | 6.715E-18 |
| 2 | 0 | 1.058E-06 | 1.299E-10 | -6.536E-14 | 1.398E-17 |
| 3 | 0 | 1.16E-06 | -1.04E-09 | 5.076E-14 | 2.48E-17 |
| 4 | 0 | 2.732E-08 | -8.295E-10 | 1.14E-13 | 8.41E-18 |
| 7 | 0 | -2.156E-07 | -1.578E-09 | 3.169E-13 | -6.203E-16 |
| 8 | 0 | 3.112E-07 | -1.221E-09 | -1.762E-13 | -3.054E-16 |
| 9 | -1 | 1.563E-07 | -2.777E-09 | 1.919E-12 | -8.292E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.55 | mm | 0.346 | printed | example 2 in text.md |
| magnification | magnification |  | -0.1298 |  | 0.000519 | printed | example 2 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.71 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The radii of surfaces 6 and 8 have lost their minus sign in the text (184.443 and 925.455). With
  minus signs, as in the other examples, the focal length is the printed one.
- The conic constant of surface 1 is garbled in the text ("-0.1006 x 10.000"). It is -1.006: with
  this value all rays meet within about 1 mm, with -0.1006 they spread over several mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.55 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
