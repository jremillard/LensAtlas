# Lithography system of four mirrors, 14 nm, NA 0.1, table II

- lens: US5805365A/table-ii
- source: US5805365A
- example: Tables II-A and II-B, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.1
- wavelength_um: 0.014
- reading: AI

## Description

A system of four aspheric mirrors that copies a mask five times smaller onto a wafer with extreme
ultraviolet light, by Sandia. Only a narrow ring around the axis is used, and mask and wafer move
under it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 892.51141 from surface 1.
- Stop: 144.83 behind surface 3, calculated.
- Numerical aperture at the object 0.02.
- Field: object heights up to 160.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1372.10112 | -204.91448 | mirror |  |
| 2 | even asphere | -25649 | 275.72702 | mirror |  |
| 3 | even asphere | 386.49655 | -405.3808 | mirror |  |
| 4 | even asphere | 521.7809 | 455.3808 | mirror |  |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.7349E-11 | -1.5779E-16 | 4.3699E-21 | -6.4418E-26 |
| 2 | 0 | -8.1042E-12 | 1.2909E-15 | -5.875E-20 | 9.9111E-25 |
| 3 | 0 | 8.2061E-09 | 1.7742E-13 | -1.1298E-17 | 0 |
| 4 | 0 | 1.0486E-10 | 5.8904E-16 | -3.7953E-21 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 150 to 160 | 0.2 |  | 0.001 | printed | text |

## Printed but not compared

- Strehl ratios and distortion at five ring radii, and the third-order aberrations: see
  [text.md](../text.md).

## Notes

- Radii have the other sign here than in the patent, where a radius is positive if the mirror is
  concave for light from the left.
- Only a narrow ring around the axis is used: 30 to 32 mm from the axis at the wafer.
- Aperture: the numerical aperture 0.1 at the image is printed. The one at the object is this times
  the magnification.
- The signs of the aspheric terms were turned too. With the other sign the picture is blurred by
  some 0.3 mm.
- Surface 3, r^6: the patent prints +1.7742e-13. The minus sign is missing: tables III-B and IV-B
  have negative values there, and with +1.7742e-13 the rays of one point miss each other by 13
  micrometers, with -1.7742e-13 by less than 0.1. After turning all signs it is +1.7742e-13 here.
- Real rays from the object heights 150 and 160 mm meet within 0.076 micrometers, and the
  magnification there is 0.2000, so the table is right.
- Stop: the text names a stop between the third and the fourth mirror, but gives no number. The
  place was calculated from the text that the image side is telecentric.
- The table was read by an AI from the text of the patent and traced before it was taken.
