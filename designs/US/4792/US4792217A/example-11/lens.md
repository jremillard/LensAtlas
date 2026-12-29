# Projection television lens, 5 lenses, F/1, f = 89.14 mm

- lens: US4792217A/example-11
- source: US4792217A
- example: example 11, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.14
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

- Object at a distance of 806.85 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.607 | 8.451 | 1.492 | asphere |
| 2 | 486.614 | 11.12 | air | asphere |
| 3 | -106.194 | 4.093 | 1.492 | asphere |
| 4 | -236.31 | 13.621 | air | asphere |
| 5 | 74.447 | 28.221 | 1.519 |  |
| 6 | -210.172 | 26.534 | air |  |
| 7 | -903.423 | 6.76 | 1.491 | asphere |
| 8 | -117.581 | 36 | air | asphere |
| 9 | -45.38 | 3.2 | 1.491 | asphere |
| 10 | -65 | 5 | 1.433 | cooling liquid |
| 11 | infinity | 13 | 1.542 | tube glass |
| 12 | -500 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.215 | -9.142E-07 | 4.255E-10 | 4.998E-13 | -1.636E-16 |
| 2 | 0 | -8.493E-07 | 2.118E-09 | -3.406E-13 | 3.142E-17 |
| 3 | 0 | 7.63E-06 | -3.05E-09 | 7.101E-13 | -8.919E-17 |
| 4 | 0 | 7.4E-06 | -4.444E-09 | 1.42E-12 | -2.379E-16 |
| 7 | 0 | -2.305E-06 | 2.2E-10 | -2.716E-12 | 1.381E-15 |
| 8 | 0 | -1.357E-06 | 3.512E-10 | -2.32E-12 | 1.246E-15 |
| 9 | -1 | 3.067E-07 | -4.795E-10 | 4.787E-13 | -1.173E-16 |
| 12 | 0 | -3.847E-07 | 4.486E-12 | 5.532E-15 | 4.472E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.14 | mm | 1.29 | printed | example 11 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 11 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.15 | printed | example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The printed focal length is the one with a flat inside of the tube glass (89.127 mm calculated).
- The second asphere of the second lens is labelled r_2 in the table. It is surface 4.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
