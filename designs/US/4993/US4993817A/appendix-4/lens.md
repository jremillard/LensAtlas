# Relay module for a rigid endoscope, each half of two cemented pairs with air between them, 1:1, F/7.14

- lens: US4993817A/appendix-4
- source: US4993817A
- example: Appendix 4, in text.md
- type: relay
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.07
- object_field_mm: 14.53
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

- Object at a distance of 0.6 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.07.
- Field: object heights up to 14.53.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.09 | 6 | 1.886 / 40.76 | LASFN31, asphere |
| 2 | -27.78 | 2.874 | 1.598 / 35.24 | TIFN5 |
| 3 | 50.246 | 181.032 | air |  |
| 4 | -50.246 | 2.874 | 1.598 / 35.24 | TIFN5 |
| 5 | 27.78 | 6 | 1.886 / 40.76 | LASFN31 |
| 6 | -142.09 | 0.6 | air | asphere |
| 7 | infinity | 0.6 | air | stop |
| 8 | 142.09 | 6 | 1.886 / 40.76 | LASFN31, asphere |
| 9 | -27.78 | 2.874 | 1.598 / 35.24 | TIFN5 |
| 10 | 50.246 | 181.032 | air |  |
| 11 | -50.246 | 2.874 | 1.598 / 35.24 | TIFN5 |
| 12 | 27.78 | 6 | 1.886 / 40.76 | LASFN31 |
| 13 | -142.09 | 0.6 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.395E-06 | -2.392E-09 | -1.628E-12 |
| 6 | 0 | 3.395E-06 | 2.392E-09 | 1.628E-12 |
| 8 | 0 | -3.395E-06 | -2.392E-09 | -1.628E-12 |
| 13 | 0 | 3.395E-06 | 2.392E-09 | 1.628E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 0.6 | mm | 1.4 | printed | BF |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists one assembly. A relay module is two of them, one behind the other, and it makes
  an image of the same size turned upside down. Here the table is written down twice, with the pupil
  plane between them as the stop. The distances then add up to the printed object-to-image distance
  (OID, about 400).
- The text says that the real lenses are 10 to 15 times smaller than the numbers of the tables.
- Corrected misprint: the thickness behind surface B is printed as 142.090, a copy of the radius
  beside it. The assembly is symmetric and the last lens is 6.000 thick. With 6.000 the distances
  add up to the printed 399.958. The Abbe number of the last lens is printed as 35.24; the same
  glass LaSFN31 has 40.76 in the first lens.
- The indexes are printed with three decimals. That moves the image by some tenths of a mm, on a
  length of 400 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
