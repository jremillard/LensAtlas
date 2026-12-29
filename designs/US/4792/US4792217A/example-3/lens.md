# Projection television lens, 5 lenses, F/1, f = 86.82 mm

- lens: US4792217A/example-3
- source: US4792217A
- example: example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.82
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

- Object at a distance of 799.84 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.836 | 7.605 | 1.492 | asphere |
| 2 | 259.243 | 6.97 | air | asphere |
| 3 | 156.037 | 3 | 1.492 | asphere |
| 4 | 98.599 | 25.734 | air | asphere |
| 5 | 70.794 | 22.437 | 1.519 |  |
| 6 | -236.639 | 22.581 | air |  |
| 7 | 285.489 | 7.887 | 1.492 | asphere |
| 8 | -283.923 | 37 | air | asphere |
| 9 | -33.764 | 4 | 1.491 | asphere |
| 10 | -47 | 5 | 1.438 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.006 | -2.541E-07 | 9.411E-11 | 3.956E-14 | -2.312E-17 |
| 2 | 0 | 3.418E-07 | 2.565E-10 | -4.913E-14 | 1.77E-17 |
| 3 | 0 | -1.544E-07 | -1.516E-10 | 1.466E-13 | -1.914E-17 |
| 4 | 0 | -7.016E-07 | -2.286E-10 | 2.178E-13 | -5.138E-17 |
| 7 | 0 | -7.349E-07 | -7.703E-10 | -4.248E-13 | -2.056E-16 |
| 8 | 0 | -8.473E-08 | -7.757E-10 | -5.346E-13 | -2.545E-17 |
| 9 | -1 | -1.237E-06 | -3.571E-10 | 8.185E-14 | -2.29E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.82 | mm | 0.347 | printed | example 3 in text.md |
| magnification | magnification |  | -0.1298 |  | 0.000519 | printed | example 3 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.69 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The conic constant of surface 1 is garbled in the text ("-0.1006 x 10.000"). It is -1.006: with
  this value all rays meet within about 1 mm, with -0.1006 they spread over several mm.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.53 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
