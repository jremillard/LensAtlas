# Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/3.33

- lens: US4993817A/appendix-1d
- source: US4993817A
- example: Appendix 1D, in text.md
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
| 1 | -109.876 | 14.212 | 1.886 / 40.76 | LASFN31, asphere |
| 2 | -23.049 | 3 | 1.607 / 37.76 | F5 |
| 3 | 35.968 | 163.663 | 1.792 / 47.23 | LAF21 |
| 4 | -35.968 | 3 | 1.607 / 37.76 | F5 |
| 5 | 23.049 | 14.212 | 1.886 / 40.76 | LASFN31 |
| 6 | 109.876 | 1 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | -109.876 | 14.212 | 1.886 / 40.76 | LASFN31, asphere |
| 9 | -23.049 | 3 | 1.607 / 37.76 | F5 |
| 10 | 35.968 | 163.663 | 1.792 / 47.23 | LAF21 |
| 11 | -35.968 | 3 | 1.607 / 37.76 | F5 |
| 12 | 23.049 | 14.212 | 1.886 / 40.76 | LASFN31 |
| 13 | 109.876 | 1.006 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 18.68 | -2.4E-06 | -2.307E-09 | -3.133E-12 |
| 6 | 18.68 | 2.4E-06 | 2.307E-09 | 3.133E-12 |
| 8 | 18.68 | -2.4E-06 | -2.307E-09 | -3.133E-12 |
| 13 | 18.68 | 2.4E-06 | 2.307E-09 | 3.133E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 1.006 | mm | 0.85 | printed | BF |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists one assembly. A relay module is two of them, one behind the other, and it makes
  an image of the same size turned upside down. Here the table is written down twice, with the pupil
  plane between them as the stop. The distances then add up to the printed object-to-image distance
  (OID, about 400).
- The text says that the real lenses are 10 to 15 times smaller than the numbers of the tables.
- The second line of the aspheric terms is named C in the table. It belongs to surface G: it has the
  terms of surface B with the other sign.
- The indexes are printed with three decimals. That moves the image by some tenths of a mm, on a
  length of 400 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
