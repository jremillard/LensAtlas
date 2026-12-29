# Projection television lens, 5 lenses, F/1, f = 88.43 mm

- lens: US4792217A/example-9
- source: US4792217A
- example: example 9, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 88.43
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

- Object at a distance of 806.83 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.052 | 8.5 | 1.492 | asphere |
| 2 | 604.632 | 11.057 | air | asphere |
| 3 | -103.317 | 4.214 | 1.492 | asphere |
| 4 | -231.734 | 15.346 | air | asphere |
| 5 | 73.227 | 28.207 | 1.519 |  |
| 6 | -200.75 | 24.67 | air |  |
| 7 | -618.812 | 6 | 1.491 | asphere |
| 8 | -124.363 | 36.806 | air | asphere |
| 9 | -42.371 | 3.2 | 1.491 | asphere |
| 10 | -63 | 5 | 1.433 | cooling liquid |
| 11 | infinity | 12 | 1.542 | tube glass |
| 12 | -280 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.15 | -9.108E-07 | 4.074E-10 | 4.98E-13 | -1.611E-16 |
| 2 | 0 | -8.191E-07 | 2.086E-09 | -3.519E-13 | 2.851E-17 |
| 3 | 0 | 7.632E-06 | -3.083E-09 | 7.003E-13 | -8.877E-17 |
| 4 | 0 | 7.359E-06 | -4.455E-09 | 1.414E-12 | -2.344E-16 |
| 7 | 0 | -2.35E-06 | 1.565E-10 | -2.847E-12 | 1.68E-15 |
| 8 | 0 | -1.361E-06 | 9.928E-11 | -2.2E-12 | 1.397E-15 |
| 9 | -1 | 1.12E-06 | -1.337E-09 | 7.709E-13 | -1.685E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.43 | mm | 2.31 | printed | example 9 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 9 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.13 | printed | example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The printed focal length is the one with a flat inside of the tube glass (88.428 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
