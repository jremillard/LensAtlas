# Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/4

- lens: US4993817A/appendix-1g
- source: US4993817A
- example: Appendix 1G, in text.md
- type: relay
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.125
- object_field_mm: 10.2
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

- Object at a distance of 2 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.125.
- Field: object heights up to 10.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.414 | 11.211 | 1.792 / 47.23 | LAF21, asphere |
| 2 | -15.949 | 3 | 1.578 / 41.22 | LF7 |
| 3 | 28.884 | 167.568 | 1.789 / 41.04 | LAF25 |
| 4 | -28.884 | 3 | 1.579 / 41.22 | LF7 |
| 5 | 15.949 | 11.211 | 1.792 / 47.23 | LAF21 |
| 6 | 65.414 | 2 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | -65.414 | 11.211 | 1.792 / 47.23 | LAF21, asphere |
| 9 | -15.949 | 3 | 1.578 / 41.22 | LF7 |
| 10 | 28.884 | 167.568 | 1.789 / 41.04 | LAF25 |
| 11 | -28.884 | 3 | 1.579 / 41.22 | LF7 |
| 12 | 15.949 | 11.211 | 1.792 / 47.23 | LAF21 |
| 13 | 65.414 | 2.003 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 16.87 | -2.983E-06 | -4.188E-09 | -7.958E-12 |
| 6 | 16.87 | 2.982E-06 | 4.188E-09 | 7.958E-12 |
| 8 | 16.87 | -2.983E-06 | -4.188E-09 | -7.958E-12 |
| 13 | 16.87 | 2.982E-06 | 4.188E-09 | 7.958E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 2.003 | mm | 0.85 | printed | BF |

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
