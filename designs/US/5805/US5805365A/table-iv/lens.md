# Lithography system of four mirrors, 14 nm, NA 0.08, table IV

- lens: US5805365A/table-iv
- source: US5805365A
- example: Tables IV-A and IV-B, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.08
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
- Stop: 144.96 behind surface 3, calculated.
- Numerical aperture at the object 0.016.
- Field: object heights up to 175.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1364.17153 | -205.01032 | mirror |  |
| 2 | even asphere | -21003 | 275.74878 | mirror |  |
| 3 | even asphere | 387.13004 | -405.3808 | mirror |  |
| 4 | even asphere | 521.7809 | 455.3808 | mirror |  |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.1069E-11 | 1.3359E-15 | -2.8081E-20 | 2.7194E-25 |
| 2 | 0 | -1.0457E-10 | 1.1621E-14 | -5.8336E-19 | 1.3643E-23 |
| 3 | 0 | 7.973E-09 | 5.7211E-13 | -3.326E-16 | 1.1216E-19 |
| 4 | 0 | 1.0437E-10 | 8.0181E-16 | -1.1665E-20 | -1.453E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 140 to 175 | 0.2 |  | 0.001 | printed | text |

## Printed but not compared

- Strehl ratios and distortion at five ring radii, and the third-order aberrations: see
  [text.md](../text.md).

## Notes

- Radii have the other sign here than in the patent, where a radius is positive if the mirror is
  concave for light from the left.
- Only a narrow ring around the axis is used: 28 to 35 mm from the axis at the wafer.
- Aperture: the numerical aperture 0.08 at the image is printed. The one at the object is this times
  the magnification.
- The signs of the aspheric terms were turned too. With the other sign the picture is blurred by
  some 0.3 mm.
- Real rays from the object heights 140 and 175 mm meet within 0.16 micrometers, and the
  magnification there is 0.2000, so the table is right.
- Stop: the text names a stop between the third and the fourth mirror, but gives no number. The
  place was calculated from the text that the image side is telecentric.
- The table was read by an AI from the text of the patent and traced before it was taken.
