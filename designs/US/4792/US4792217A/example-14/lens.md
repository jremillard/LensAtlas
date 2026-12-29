# Projection television lens, 5 lenses, F/1, f = 86.91 mm

- lens: US4792217A/example-14
- source: US4792217A
- example: example 14, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.91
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

- Object at a distance of 814.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.656 | 6.25 | 1.492 | asphere |
| 2 | 241.508 | 12.913 | air | asphere |
| 3 | -95.794 | 4.796 | 1.492 | asphere |
| 4 | -178.801 | 20.666 | air | asphere |
| 5 | 58.522 | 30.013 | 1.519 |  |
| 6 | -332.372 | 10.831 | air |  |
| 7 | 389.87 | 4.5 | 1.491 | asphere |
| 8 | -10442.473 | 42.33 | air | asphere |
| 9 | -52.564 | 3.2 | 1.624 |  |
| 10 | infinity | 4.5 | 1.433 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | -596.854 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.126 | -1.515E-06 | -7.488E-11 | 1.747E-13 | -3.014E-17 |
| 2 | 0 | -1.574E-06 | 1.677E-09 | -5.458E-13 | 8.826E-17 |
| 3 | 0 | 7.897E-06 | -2.863E-09 | 8.784E-13 | -1.438E-16 |
| 4 | 0 | 7.516E-06 | -4.235E-09 | 1.396E-12 | -2.203E-16 |
| 7 | 0 | -1.427E-06 | -3.186E-09 | 4.335E-13 | 9.215E-16 |
| 8 | 0 | -2.058E-07 | -2.442E-09 | 4.03E-13 | 9.323E-16 |
| 12 | 0 | 6.791E-08 | 8.234E-12 | 7.362E-16 | -3.245E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.91 | mm | 2.08 | printed | example 14 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 14 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 2.62 | printed | example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The printed focal length is the one with a flat inside of the tube glass (87.967 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 2 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
