# Projection television lens, 5 lenses, F/1, f = 87.65 mm

- lens: US4792217A/example-8
- source: US4792217A
- example: example 8, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 87.65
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

- Object at a distance of 806.71 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.89 | 8.5 | 1.492 | asphere |
| 2 | 563.116 | 11.737 | air | asphere |
| 3 | -109.643 | 4.299 | 1.492 | asphere |
| 4 | -293.821 | 20.117 | air | asphere |
| 5 | 68.684 | 23.009 | 1.519 |  |
| 6 | -252.248 | 22.621 | air |  |
| 7 | -1638.876 | 5 | 1.491 | asphere |
| 8 | -155.408 | 39.516 | air | asphere |
| 9 | -38.505 | 3.2 | 1.491 | asphere |
| 10 | -55 | 5 | 1.433 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | -368.913 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.856 | -9.674E-07 | 2.689E-10 | 4.717E-13 | -1.331E-16 |
| 2 | 0 | -9.379E-07 | 1.937E-09 | -3.829E-13 | 4.519E-17 |
| 3 | 0 | 7.735E-06 | -3.119E-09 | 7.03E-13 | -9.336E-17 |
| 4 | 0 | 7.476E-06 | -4.46E-09 | 1.37E-12 | -2.204E-16 |
| 7 | 0 | -2.16E-06 | -1.483E-10 | -2.878E-12 | 2.036E-15 |
| 8 | 0 | -1.008E-06 | -4.783E-10 | -1.924E-12 | 1.615E-15 |
| 9 | -1 | 2.225E-06 | -2.43E-09 | 1.268E-12 | -2.874E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.65 | mm | 1.68 | printed | example 8 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 8 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The printed focal length is the one with a flat inside of the tube glass (87.633 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
