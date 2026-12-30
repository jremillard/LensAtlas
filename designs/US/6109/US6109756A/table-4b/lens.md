# Lithography system of four mirrors, 13.4 nm, embodiment 4

- lens: US6109756A/table-4b
- source: US6109756A
- example: Tables 4A to 4C, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.1
- wavelength_um: 0.0134
- reading: AI

## Description

A reduction system of four aspheric mirrors for wafer scanners with extreme ultraviolet light of
13.4 nm, by Nikon, from the patent "Catoptric reduction projection optical system". Only a narrow
ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 869.53113 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.025.
- Field: object heights up to 200.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -991.30343 | -106.493198 | mirror |  |
| 2 | even asphere | infinity | 178.870735 | mirror |  |
| 3 | even asphere | 352.78285 | -142.50534 | mirror |  |
| 4 | sphere | infinity | -266.696202 | air | stop |
| 5 | even asphere | 535.95966 | 465.96253 | mirror |  |
| 6 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.089322 | 1.27693E-09 | 2.05777E-14 | -1.98839E-19 | 6.22395E-24 |
| 2 | 0 | -8.03869E-10 | 1.41387E-14 | -9.00942E-19 | 2.24193E-23 |
| 3 | 1.782655 | 8.26238E-10 | 1.16059E-13 | -4.26916E-17 | 9.28237E-21 |
| 5 | 0.163145 | -3.88006E-11 | -1.05721E-16 | 3.17343E-21 | -1.23072E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.1. The one at the object is
  calculated with the magnification.
- Field: a narrow arc at the object height 200, 50 at the image.
- Real rays from the object height 200 through the stop meet within 0.03 micrometer at the printed
  image plane, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
