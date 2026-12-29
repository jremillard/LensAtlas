# Projection television lens, 5 lenses, F/1, f = 86.32 mm

- lens: US4761063A/example-2
- source: US4761063A
- example: example 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.32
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

- Object at a distance of 800.54 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.675 | 10.898 | 1.492 / 58.2 | asphere |
| 2 | -665.404 | 8.641 | air | asphere |
| 3 | 159.921 | 3 | 1.596 / 30.8 | asphere |
| 4 | 78.401 | 22.63 | air | asphere |
| 5 | 70.461 | 21.899 | 1.519 / 64.2 |  |
| 6 | -185.694 | 21.774 | air |  |
| 7 | 229.77 | 8.158 | 1.492 / 58.2 | asphere |
| 8 | -365.17 | 37 | air | asphere |
| 9 | -31.735 | 4 | 1.491 / 58.2 | asphere |
| 10 | -48 | 5 | 1.438 / 63.8 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 / 55 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.006 | -6.157E-07 | 1.706E-10 | -5.978E-14 | -1.401E-17 |
| 2 | 0 | 6.057E-07 | -3.946E-11 | -6.124E-14 | -6.421E-18 |
| 3 | 0 | -5.906E-08 | -4.229E-10 | 3.77E-14 | 9.948E-18 |
| 4 | 0 | -1.031E-06 | -3.683E-10 | 1.53E-13 | -1.536E-17 |
| 7 | 0 | -7.429E-09 | -1.315E-09 | 8.187E-13 | -9.203E-16 |
| 8 | 0 | 5.11E-07 | -1.012E-09 | 2.921E-13 | -5.759E-16 |
| 9 | -1 | 3.271E-07 | -2.862E-09 | 2.012E-12 | -8.8E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.32 | mm | 0.345 | printed | example 2 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.64 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The conic constant of surface 1 is garbled in the text ("-0.1006 x 10.000"). It is -1.006: with
  this value all rays meet within about 1 mm, with -0.1006 they spread over several mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.49 mm behind the phosphor.
- The magnification of 0.1298 is not printed here, but it is in US4792217A, which has example 1 as
  its example 5. It is taken for this example too.
- The table was read by an AI from the text of the patent and traced before it was taken.
