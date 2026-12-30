# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2

- lens: US6985210B2/table-1
- source: US6985210B2
- example: Table 1, FIG. 2, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.2
- wavelength_um: 0.0134
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. Six aspheric mirrors on
one axis and no lens, because no glass lets light of 13.4 nm pass. Only a narrow ring outside the
axis is used. The light makes an image on the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens needs no index.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 806.775 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.05.
- Field: image heights up to 31.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1997.63 | -328.184 | mirror | concave mirror |
| 2 | sphere | infinity | -399.404 | air | stop |
| 3 | even asphere | 1148.069 | 649.7918 | mirror | concave mirror |
| 4 | sphere | infinity | 132.9323 | air | intermediate image |
| 5 | even asphere | 486.7841 | -277.569 | mirror | convex mirror |
| 6 | even asphere | 660.9159 | 890.6587 | mirror | concave mirror |
| 7 | even asphere | 393.8628 | -476.472 | mirror | convex mirror |
| 8 | even asphere | 580.3377 | 501.472 | mirror | concave mirror |
| 9 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -91.388 | 5.4676E-10 | 7.0301E-15 | -1.4409E-19 | 2.1657E-25 | 5.5712E-30 |
| 3 | -0.6493 | 3.7924E-11 | 3.2952E-18 | -1.1462E-21 | 8.4115E-26 | -4.902E-30 |
| 5 | -0.23288 | 3.3571E-10 | 1.824E-14 | -1.9218E-19 | -4.2667E-23 | 2.9468E-27 |
| 6 | -0.006418 | 3.9345E-11 | 1.8257E-16 | -6.9023E-22 | 1.3692E-26 | -6.2042E-32 |
| 7 | 1.5857 | -1.7764E-09 | 7.797E-14 | -1.2619E-18 | 5.4017E-22 | -3.8012E-26 |
| 8 | 0.089884 | -4.2455E-12 | 1.4898E-17 | 1.4824E-22 | -7.055E-28 | 6.6775E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.2 |  | 0.002 | printed | text |
| image | paraxial image behind the last surface of the table |  | 501.472 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term E (A12) of the third mirror is printed as 2.9468E-23. 2.9468e-27 is used. The
  light on the axis hardly notices the difference, but in the ring that is used there is no image
  with the printed number. Light from the edge of the field shows it: as printed the blur in the
  image is several millimeters there, with this value 0.2 micrometer.
- Aperture: the numerical aperture 0.2 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring 2 mm wide with the mean radius 30 mm in the image.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
