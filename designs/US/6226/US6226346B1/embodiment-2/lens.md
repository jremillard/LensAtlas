# Lithography system of four mirrors, 13.4 nm, NA 0.12

- lens: US6226346B1/embodiment-2
- source: US6226346B1
- example: Tables 12 and 13, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.12
- wavelength_um: 0.0134
- reading: AI

## Description

A reduction system of four aspheric mirrors for extreme ultraviolet light of 13.4 nm, by the
University of California, from the patent "Reflective optical imaging systems with balanced
distortion". Only a narrow ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 726.688 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.03.
- Field: object heights up to 212.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1824 | -631.705 | mirror | mirror |
| 2 | even asphere | 1023.6 | 530.859078 | mirror | mirror |
| 3 | even asphere | 368.175 | -218.256865 | mirror | mirror, stop |
| 4 | even asphere | 439.834 | 382.841399 | mirror | mirror |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -13.4707 | 0 | 9.01583E-16 | -5.05445E-20 | 3.95161E-25 |
| 2 | -0.5174 | 0 | -2.8212E-17 | -1.39503E-21 | 7.55667E-27 |
| 3 | 0.4079 | 0 | 4.38938E-15 | 0 | 0 |
| 4 | 0.1556 | 0 | 3.89015E-16 | -1.10815E-20 | 4.03012E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 208 to 212 | 0.25 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.12. The one at the object is
  calculated with the magnification.
- Field: a narrow ring with a radius of about 53 mm at the image.
- Stop: the text puts it on the third mirror.
- Real rays from the object heights 208 to 212 through the stop meet within 0.64 micrometer at the
  printed image plane, and the magnification there is 0.2500, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
