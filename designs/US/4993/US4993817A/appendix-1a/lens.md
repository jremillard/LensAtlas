# Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/4

- lens: US4993817A/appendix-1a
- source: US4993817A
- example: Appendix 1A, in text.md
- type: relay
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.125
- object_field_mm: 12.5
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
- Numerical aperture at the object 0.125.
- Field: object heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.111 | 10.602 | 1.792 / 47.23 | LAF21, asphere |
| 2 | -15.873 | 5.506 | 1.570 / 42.56 | LF6 |
| 3 | 30.551 | 165.602 | 1.792 / 47.23 | LAF21 |
| 4 | -30.551 | 5.506 | 1.570 / 42.56 | LF6 |
| 5 | 15.873 | 10.602 | 1.792 / 47.23 | LAF21 |
| 6 | 63.111 | 1 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | -63.111 | 10.602 | 1.792 / 47.23 | LAF21, asphere |
| 9 | -15.873 | 5.506 | 1.570 / 42.56 | LF6 |
| 10 | 30.551 | 165.602 | 1.792 / 47.23 | LAF21 |
| 11 | -30.551 | 5.506 | 1.570 / 42.56 | LF6 |
| 12 | 15.873 | 10.602 | 1.792 / 47.23 | LAF21 |
| 13 | 63.111 | 1.008 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 15.16 | -3.126E-06 | -5.248E-09 | -1.507E-11 |
| 6 | 15.16 | 3.126E-06 | 5.248E-09 | 1.507E-11 |
| 8 | 15.16 | -3.126E-06 | -5.248E-09 | -1.507E-11 |
| 13 | 15.16 | 3.126E-06 | 5.248E-09 | 1.507E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 1.008 | mm | 0.85 | printed | BF |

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
