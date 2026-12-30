# Lithography system of four mirrors, 13.4 nm, embodiment 5

- lens: US6109756A/table-5b
- source: US6109756A
- example: Tables 5A to 5C, in text.md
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

- Object at a distance of 749.589157 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.025.
- Field: object heights up to 200.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1014.67649 | -100.710099 | mirror |  |
| 2 | even asphere | infinity | 167.308966 | mirror |  |
| 3 | even asphere | 354.6471 | -148.155383 | mirror |  |
| 4 | sphere | infinity | -265.558278 | air | stop |
| 5 | even asphere | 533.67214 | 468.91176 | mirror |  |
| 6 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.341496 | 7.39963E-10 | 3.1348E-14 | -6.23481E-19 | 1.131E-23 |
| 2 | 0 | -1.58741E-09 | 4.20408E-14 | -2.75394E-18 | 6.88212E-23 |
| 3 | 1.860936 | 1.0707E-09 | 1.27023E-13 | -4.45474E-17 | 9.65151E-21 |
| 5 | 0.158756 | -4.37704E-11 | -1.24911E-16 | 2.16088E-21 | -7.98299E-26 |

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
