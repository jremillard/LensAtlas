# Projection television lens, 5 lenses, F/1, f = 86.39 mm

- lens: US4761063A/example-3
- source: US4761063A
- example: example 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.39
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

- Object at a distance of 800.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.014 | 11 | 1.492 / 58.2 | asphere |
| 2 | -185.983 | 6.286 | air | asphere |
| 3 | 312.244 | 3 | 1.596 / 30.8 | asphere |
| 4 | 91.275 | 27.423 | air | asphere |
| 5 | 72.22 | 21.271 | 1.519 / 64.2 |  |
| 6 | -179.623 | 21.411 | air |  |
| 7 | 343.591 | 6.609 | 1.492 / 58.2 | asphere |
| 8 | -313.07 | 37 | air | asphere |
| 9 | -31.873 | 4 | 1.491 / 58.2 | asphere |
| 10 | -48 | 5 | 1.438 / 63.8 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 / 55 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.006 | -9.464E-07 | 8.1E-10 | -2.905E-13 | 7.635E-18 |
| 2 | 0 | 2.212E-06 | -3.631E-10 | -1.13E-13 | 7.683E-18 |
| 3 | 0 | 3.87E-06 | -3.185E-09 | 8.07E-13 | -6.082E-17 |
| 4 | 0 | 1.382E-06 | -2.376E-09 | 7.996E-13 | -8.13E-17 |
| 7 | 0 | -1.249E-08 | -1.552E-09 | 1.025E-12 | -9.037E-16 |
| 8 | 0 | 5.111E-07 | -1.346E-09 | 7.013E-13 | -6.797E-16 |
| 9 | -1 | 6.202E-07 | -3.808E-09 | 3.019E-12 | -1.197E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.39 | mm | 0.346 | printed | example 3 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.6 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The conic constant of surface 1 is garbled in the text ("-0.1006 x 10.000"). It is -1.006: with
  this value all rays meet within about 1 mm, with -0.1006 they spread over several mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.46 mm behind the phosphor.
- The magnification of 0.1298 is not printed here, but it is in US4792217A, which has example 1 as
  its example 5. It is taken for this example too.
- The table was read by an AI from the text of the patent and traced before it was taken.
