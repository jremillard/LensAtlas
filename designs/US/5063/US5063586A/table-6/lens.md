# Lithography system of four mirrors, 13 nm, NA 0.08

- lens: US5063586A/table-6
- source: US5063586A
- example: Tables VI to IX, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2001
- numerical_aperture: 0.08
- wavelength_um: 0.013
- reading: AI

## Description

A reduction system of four aspheric mirrors for extreme ultraviolet light of 13 nm, by AT&T Bell
Laboratories, from the patent "Apparatus for semiconductor lithography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 460.7807 from surface 1.
- Stop: surface 3, diameter 17.9239.
- Numerical aperture at the object 0.016008.
- Field: image heights up to 26.6.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 392.0200400644 | -276.9094 | mirror | mirror |
| 2 | even asphere | 448.2134213027 | 289.2205 | mirror | mirror |
| 3 | sphere | infinity | -0.1432 | air | stop |
| 4 | even asphere | 250.8182946864 | -129.3603 | mirror | mirror |
| 5 | even asphere | 234.5672351795 | 156.4125 | mirror | mirror |
| 6 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.752716 | 0 | -1.55889E-14 | 0 | 0 |
| 2 | -0.09439 | 0 | 0 | 0 | 0 |
| 4 | 1.06951 | 0 | -4.36798E-13 | 0 | 0 |
| 5 | 0.180827 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2001 |  | 0.0008 | printed | Table IX |
| f | focal length |  | 150.0583 | mm | 0.6 | printed | Table IX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.08. The one at the object is
  calculated with the magnification.
- Aperture: the F-number at the image is 6.25, so NA 0.08.
- Field: the paraxial image height is 26.5 mm. The printed field at the wafer is a small rectangle
  away from the axis.
- Stop: the table has it as a row of its own, 0.1432 mm behind the vertex of the third mirror, with
  a diameter of 17.9239 mm. Its middle lies 8.4717 mm beside the axis. The table here has it on the
  axis.
- The second and the fourth mirror are plain conic surfaces.
- With NA 0.08 the path difference on the axis is 0.075 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
