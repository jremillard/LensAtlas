# Lithography system of four mirrors, 13 nm, NA 0.1, table 2

- lens: US6577443B2/table-2
- source: US6577443B2
- example: Table 2, in text.md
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

- Object at a distance of 853.554 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.025.
- Field: object heights up to 206.5.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 917.9364787957 | -474.629 | mirror | mirror |
| 2 | even asphere | 831.7391665974 | 671.256 | mirror | mirror |
| 3 | even asphere | 270.775229482 | -136.037 | mirror | mirror, stop |
| 4 | even asphere | 278.4196898405 | 198.191 | mirror | mirror |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.738027 | 0 | 3.65218E-16 | -1.37411E-20 | 0 |
| 2 | 0.031851 | 0 | 1.38321E-17 | -6.58953E-23 | 0 |
| 3 | 1.579939 | 0 | -1.26703E-13 | 3.53973E-16 | 0 |
| 4 | 0.316575 | 0 | 3.15592E-15 | 1.74158E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 201.5 to 206.5 | 0.25 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.1. The one at the object is
  calculated with the magnification.
- Field: a narrow ring. The patent prints its middle radius and width at the image. At the object it
  reaches from 201.5 to 206.5 mm.
- Distances: the patent prints them in parts. Those of the table here are sums of the printed parts.
- Real rays from the object heights 201.5 to 206.5 through the stop meet within 0.8 micrometer at
  the printed image plane. At a plane 0.004 mm away from it the path difference is at most 0.06 of a
  wavelength. The magnification is 0.2500, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
