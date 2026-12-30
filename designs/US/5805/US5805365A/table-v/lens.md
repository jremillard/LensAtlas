# Lithography system of four mirrors, 13.4 nm, NA 0.085, table V

- lens: US5805365A/table-v
- source: US5805365A
- example: Tables V-A and V-B, in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.085
- wavelength_um: 0.0134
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

- Object at a distance of 892.267 from surface 1.
- Stop: 144.53 behind surface 3, calculated.
- Numerical aperture at the object 0.017.
- Field: object heights up to 175.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1355.429 | -214.8231 | mirror |  |
| 2 | even asphere | -15648 | 275.7488 | mirror |  |
| 3 | even asphere | 388.9355 | -405.38 | mirror |  |
| 4 | even asphere | 521.7809 | 455.38 | mirror |  |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -6.573293E-11 | 1.372166E-15 | -5.280091E-20 | 1.324229E-24 | -1.427363E-29 |
| 2 | 0 | -3.432741E-11 | 6.857198E-15 | -4.041393E-19 | 2.096367E-23 | -5.597392E-28 |
| 3 | 0 | 8.12047E-09 | 3.007218E-13 | -1.453594E-17 | -4.467772E-20 | 2.026248E-23 |
| 4 | 0 | 9.9642E-11 | 4.21549E-15 | -1.169804E-18 | 1.860431E-22 | -1.150032E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 140 to 175 | 0.2 |  | 0.001 | printed | text |
| f | focal length |  | 808.515 | mm | 3.23 | printed | text, General Lens Data |

## Printed but not compared

- Strehl ratios and distortion at five ring radii, and the third-order aberrations: see
  [text.md](../text.md).

## Notes

- Radii have the other sign here than in the patent, where a radius is positive if the mirror is
  concave for light from the left.
- Only a narrow ring around the axis is used: 28 to 35 mm from the axis at the wafer.
- Aperture: the numerical aperture 0.085 at the image is printed. The one at the object is this
  times the magnification.
- Object distance: the table prints 4936.0530 from the mask to a partial stop and -4936.0530 from
  there to mirror M1, which can not both be right. The distance here, 892.267, is the one that puts
  the image on the wafer plane of the table. In table IV-A it is 892.555.
- Real rays from the object heights 140 and 175 mm meet within 0.42 micrometers, and the
  magnification there is 0.2000, so the table is right.
- Stop: the text names a stop between the third and the fourth mirror, but gives no number. The
  place was calculated from the text that the image side is telecentric.
- The table was read by an AI from the text of the patent and traced before it was taken.
