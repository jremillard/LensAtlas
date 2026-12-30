# Relay module for a rigid endoscope, each half of five parts cemented, flat ends, 1:1, F/3.33

- lens: US4993817A/appendix-2
- source: US4993817A
- example: Appendix 2, in text.md
- type: relay
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1502
- object_field_mm: 15.16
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

- Object at a distance of 14.312 from surface 1, in a medium 1.761 / 47.57.
- Stop: surface 5.
- Numerical aperture at the object 0.1502.
- Field: object heights up to 15.16.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.358 | 3 | 1.578 / 41.22 | LF7, asphere |
| 2 | 102.675 | 165.773 | 1.723 / 50.17 | LAK10 |
| 3 | -102.675 | 3 | 1.578 / 41.22 | LF7 |
| 4 | 23.358 | 14.312 | 1.761 / 47.56 | LAFN24, asphere |
| 5 | infinity | 14.312 | 1.761 / 47.57 | stop, joint of the two assemblies, LAFN24 |
| 6 | -23.358 | 3 | 1.578 / 41.22 | LF7, asphere |
| 7 | 102.675 | 165.773 | 1.723 / 50.17 | LAK10 |
| 8 | -102.675 | 3 | 1.578 / 41.22 | LF7 |
| 9 | 23.358 | 14.312 | 1.761 / 47.56 | LAFN24, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.5748 | 6.755E-06 | 1.104E-09 |
| 4 | -0.5748 | -6.755E-06 | -1.104E-09 |
| 6 | -0.5748 | 6.755E-06 | 1.104E-09 |
| 9 | -0.5748 | -6.755E-06 | -1.104E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 14.312 | mm | 0.85 | printed | BF (0 means the end face) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists one assembly. A relay module is two of them, one behind the other, and it makes
  an image of the same size turned upside down. Here the table is written down twice, with the pupil
  plane between them as the stop. The distances then add up to the printed object-to-image distance
  (OID, about 400).
- The text says that the real lenses are 10 to 15 times smaller than the numbers of the tables.
- Corrected misprint: the conic constant is printed with the exponent E+00. With E-01, one tenth of
  it, the path difference on the axis is 1 wave; as printed it is some hundred waves. The same holds
  for appendices 1L, 2 and 3C.
- The flat end faces lie in the image planes and in the pupil plane, so object and image are inside
  the glass.
- The indexes are printed with three decimals. That moves the image by some tenths of a mm, on a
  length of 400 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
