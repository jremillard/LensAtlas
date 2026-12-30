# Lithography system of four mirrors, 14 nm, NA 0.1, table III

- lens: US5805365A/table-iii
- source: US5805365A
- example: Tables III-A and III-B, in text.md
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

- Object at a distance of 892.55498 from surface 1.
- Stop: 145.22 behind surface 3, calculated.
- Numerical aperture at the object 0.02.
- Field: object heights up to 162.5.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1369.43678 | -205.01032 | mirror |  |
| 2 | even asphere | -23863 | 275.74878 | mirror |  |
| 3 | even asphere | 386.7155 | -405.3808 | mirror |  |
| 4 | even asphere | 521.7809 | 455.3808 | mirror |  |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.1662E-11 | -1.0687E-16 | 9.064E-21 | -1.7143E-25 |
| 2 | 0 | -2.3473E-11 | 2.2376E-15 | -2.8488E-20 | -1.6903E-24 |
| 3 | 0 | 8.1292E-09 | 3.3199E-13 | -1.4574E-16 | 4.6711E-20 |
| 4 | 0 | 1.0401E-10 | 9.6063E-16 | -7.4783E-20 | 5.1145E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 149.5 to 162.5 | 0.2 |  | 0.001 | printed | text |

## Printed but not compared

- Strehl ratios and distortion at five ring radii, and the third-order aberrations: see
  [text.md](../text.md).

## Notes

- Radii have the other sign here than in the patent, where a radius is positive if the mirror is
  concave for light from the left.
- Only a narrow ring around the axis is used: 29.9 to 32.5 mm from the axis at the wafer.
- Aperture: the numerical aperture 0.1 at the image is printed. The one at the object is this times
  the magnification.
- The signs of the aspheric terms were turned too. With the other sign the picture is blurred by
  some 0.3 mm.
- Real rays from the object heights 149.5 and 162.5 mm meet within 0.24 micrometers, and the
  magnification there is 0.2000, so the table is right.
- Stop: the text names a stop between the third and the fourth mirror, but gives no number. The
  place was calculated from the text that the image side is telecentric.
- The table was read by an AI from the text of the patent and traced before it was taken.
