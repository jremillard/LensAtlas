# Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/3.33

- lens: US4993817A/appendix-1b
- source: US4993817A
- example: Appendix 1B, in text.md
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
| 1 | -110.974 | 13.985 | 1.807 / 46.13 | LASFN30, asphere |
| 2 | -21.284 | 3.006 | 1.578 / 41.22 | LF7 |
| 3 | 37.398 | 164.099 | 1.792 / 47.23 | LAF21 |
| 4 | -37.398 | 3 | 1.578 / 41.22 | LF7 |
| 5 | 21.284 | 13.985 | 1.807 / 46.13 | LASFN30 |
| 6 | 110.974 | 1 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | -110.974 | 13.985 | 1.807 / 46.13 | LASFN30, asphere |
| 9 | -21.284 | 3.006 | 1.578 / 41.22 | LF7 |
| 10 | 37.398 | 164.099 | 1.792 / 47.23 | LAF21 |
| 11 | -37.398 | 3 | 1.578 / 41.22 | LF7 |
| 12 | 21.284 | 13.985 | 1.807 / 46.13 | LASFN30 |
| 13 | 110.974 | 1.017 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 18.49 | -3.019E-06 | -3.764E-09 | -6.49E-12 |
| 6 | 18.49 | 3.019E-06 | 3.764E-09 | 6.49E-12 |
| 8 | 18.49 | -3.019E-06 | -3.764E-09 | -6.49E-12 |
| 13 | 18.49 | 3.019E-06 | 3.764E-09 | 6.49E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 1.017 | mm | 0.85 | printed | BF |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists one assembly. A relay module is two of them, one behind the other, and it makes
  an image of the same size turned upside down. Here the table is written down twice, with the pupil
  plane between them as the stop. The distances then add up to the printed object-to-image distance
  (OID, about 400).
- The text says that the real lenses are 10 to 15 times smaller than the numbers of the tables.
- Corrected misprint: the radius of surface B is printed as 110.974, without its minus sign. The
  table of the end elements in the text calls it concave, and the assembly is symmetric (surface G
  is 110.974). As printed there is no image at all.
- The indexes are printed with three decimals. That moves the image by some tenths of a mm, on a
  length of 400 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
