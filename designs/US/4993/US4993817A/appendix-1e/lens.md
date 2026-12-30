# Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/3.33

- lens: US4993817A/appendix-1e
- source: US4993817A
- example: Appendix 1E, in text.md
- type: relay
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1502
- object_field_mm: 15.0
- wavelength_um: 0.5461
- reading: AI

## Description

A module that carries the picture through the tube of a rigid endoscope. It has two equal
assemblies. In each one a long glass rod in the middle, two negative lenses of low index and two
positive ones of high index are cemented to one piece, so that there are few surfaces between glass
and air. Aspheric surfaces allow a wide opening.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1502.
- Field: object heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.327 | 1.761 / 47.57 | LAFN24, asphere |
| 2 | -24.819 | 3 | 1.578 / 41.22 | LF7 |
| 3 | 79.03 | 166.99 | 1.723 / 50.17 | LAK10 |
| 4 | -79.03 | 3 | 1.578 / 41.22 | LF7 |
| 5 | 24.819 | 12.327 | 1.761 / 47.57 | LAFN24 |
| 6 | infinity | 1 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | infinity | 12.327 | 1.761 / 47.57 | LAFN24, asphere |
| 9 | -24.819 | 3 | 1.578 / 41.22 | LF7 |
| 10 | 79.03 | 166.99 | 1.723 / 50.17 | LAK10 |
| 11 | -79.03 | 3 | 1.578 / 41.22 | LF7 |
| 12 | 24.819 | 12.327 | 1.761 / 47.57 | LAFN24 |
| 13 | infinity | 1.0448 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.49E-06 | -2.162E-09 | -1.722E-12 |
| 6 | 0 | 2.49E-06 | 2.162E-09 | 1.722E-12 |
| 8 | 0 | -2.49E-06 | -2.162E-09 | -1.722E-12 |
| 13 | 0 | 2.49E-06 | 2.162E-09 | 1.722E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 1.0448 | mm | 0.85 | printed | BF |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists one assembly. A relay module is two of them, one behind the other, and it makes
  an image of the same size turned upside down. Here the table is written down twice, with the pupil
  plane between them as the stop. The distances then add up to the printed object-to-image distance
  (OID, about 400).
- The text says that the real lenses are 10 to 15 times smaller than the numbers of the tables.
- The indexes are printed with three decimals. That moves the image by some tenths of a mm, on a
  length of 400 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
