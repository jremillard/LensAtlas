# Lithography system of four mirrors, 13 nm, NA 0.1, table 1

- lens: US6577443B2/table-1
- source: US6577443B2
- example: Table 1, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.1
- wavelength_um: 0.013
- reading: AI

## Description

A reduction system of four aspheric mirrors for extreme ultraviolet light of 13 nm, by Zeiss, from
the patent "Reduction objective for extreme ultraviolet lithography". Only a narrow ring around the
axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 480.649 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.025.
- Field: object heights up to 102.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 707.3636556554 | -380.421 | mirror | mirror |
| 2 | even asphere | 881.9119851839 | 1176.606 | mirror | mirror |
| 3 | even asphere | 248.4718978284 | -117.968 | mirror | mirror, stop |
| 4 | even asphere | 237.1803994118 | 209.488 | mirror | mirror |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.643893 | 0 | -6.97355E-15 | 7.87388E-20 | 0 |
| 2 | -0.232793 | 0 | -5.35926E-17 | 3.35875E-23 | 0 |
| 3 | 3.006678 | 0 | 3.76117E-13 | -1.43488E-15 | 0 |
| 4 | 0.289323 | 0 | 8.76473E-15 | -5.59142E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 98 to 102 | 0.25 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.1. The one at the object is
  calculated with the magnification.
- Misprint: the conic constant of the aspheric mirror A(3) is printed as 6.006678. 3.006678 is used.
  Only so do the rays from the ring meet in one point.
- Field: a narrow ring. The patent prints its middle radius and width at the image. At the object it
  reaches from 98 to 102 mm.
- Distances: the patent prints them in parts. Those of the table here are sums of the printed parts.
- Real rays from the object heights 98 to 102 through the stop meet within 2.7 micrometer at the
  printed image plane. At a plane 0.012 mm away from it the path difference is at most 0.13 of a
  wavelength. The printed radii are rounded, which explains the shift. The magnification is 0.2499.
- The table was read by an AI from the text of the patent and traced before it was taken.
