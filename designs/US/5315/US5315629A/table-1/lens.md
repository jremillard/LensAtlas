# Lithography system of four mirrors, 13 nm, NA 0.1

- lens: US5315629A/table-1
- source: US5315629A
- example: Tables I and II, in text.md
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

A reduction system of four aspheric mirrors for extreme ultraviolet light of 13 nm, by AT&T Bell
Laboratories, from the patent "Ringfield lithography". Only a narrow ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 571.7951 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.025.
- Field: object heights up to 127.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -523.6945603846 | -179.023 | mirror | mirror |
| 2 | even asphere | -207.9378182748 | 155.2065 | mirror | mirror |
| 3 | even asphere | -4275.5141305742 | -183.9781 | mirror | mirror, stop |
| 4 | even asphere | 360.3850353718 | 267.7691 | mirror | mirror |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.077053 | 0 | 2.46937E-15 | -6.20497E-20 | 0 |
| 2 | 0.715402 | 0 | 5.0954E-13 | -1.67291E-16 | 0 |
| 3 | 0 | 5.10668E-09 | 2.45781E-13 | -3.9408E-16 | 0 |
| 4 | 0.289531 | 0 | 1.09237E-15 | 7.89267E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 125 to 127 | 0.25 |  | 0.004 | printed | text |
| f | focal length |  | 936.2025 | mm | 3.74 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.1. The one at the object is
  calculated with the magnification.
- Misprint: the term B of the aspheric mirror A(1) is printed as -2.46937E-15. +2.46937E-15 is used.
  Only so do the rays from the ring meet in one point.
- Misprint: the exponent of one term is printed as E-113. E-13 is used.
- Field: a ring at the image height of about 31.5 mm.
- Stop: on the third mirror.
- Real rays from the object heights 125 to 127 through the stop meet within 5 micrometer at the
  printed image plane and within 0.078 micrometer 0.025 mm away from it. The printed radii are
  rounded, which explains the shift. The magnification is 0.2500.
- The table was read by an AI from the text of the patent and traced before it was taken.
