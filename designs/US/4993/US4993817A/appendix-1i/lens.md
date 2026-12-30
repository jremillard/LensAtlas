# Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/2.27

- lens: US4993817A/appendix-1i
- source: US4993817A
- example: Appendix 1I, in text.md
- type: relay
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.2203
- object_field_mm: 17.3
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
- Numerical aperture at the object 0.2203.
- Field: object heights up to 17.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.497 | 15.74 | 1.813 / 40.36 | LASF3, asphere |
| 2 | -22.623 | 4 | 1.590 / 29.62 | Polycarbonate |
| 3 | 43.034 | 157.9 | 1.855 / 23.64 | SF57 |
| 4 | -43.034 | 4 | 1.590 / 29.62 | Polycarbonate |
| 5 | 22.623 | 15.74 | 1.813 / 40.36 | LASF3 |
| 6 | 125.497 | 2 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | -125.497 | 15.74 | 1.813 / 40.36 | LASF3, asphere |
| 9 | -22.623 | 4 | 1.590 / 29.62 | Polycarbonate |
| 10 | 43.034 | 157.9 | 1.855 / 23.64 | SF57 |
| 11 | -43.034 | 4 | 1.590 / 29.62 | Polycarbonate |
| 12 | 22.623 | 15.74 | 1.813 / 40.36 | LASF3 |
| 13 | 125.497 | 2 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 33.23 | -1.722E-06 | -1.307E-09 | -1.208E-12 |
| 6 | 33.23 | 1.722E-06 | 1.307E-09 | 1.208E-12 |
| 8 | 33.23 | -1.722E-06 | -1.307E-09 | -1.208E-12 |
| 13 | 33.23 | 1.722E-06 | 1.307E-09 | 1.208E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 2 | mm | 0.85 | printed | BF |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists one assembly. A relay module is two of them, one behind the other, and it makes
  an image of the same size turned upside down. Here the table is written down twice, with the pupil
  plane between them as the stop. The distances then add up to the printed object-to-image distance
  (OID, about 400).
- The text says that the real lenses are 10 to 15 times smaller than the numbers of the tables.
- Corrected misprint: the term AD of surface G is printed as 2.722E-06. Surface B has -1.722E-06 and
  the assembly is symmetric. With 1.722E-06 the path difference on the axis falls from 35 to 2
  waves.
- The indexes are printed with three decimals. That moves the image by some tenths of a mm, on a
  length of 400 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
