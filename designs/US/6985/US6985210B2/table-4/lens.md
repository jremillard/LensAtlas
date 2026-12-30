# Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2

- lens: US6985210B2/table-4
- source: US6985210B2
- example: Table 4, FIG. 3, in text.md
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

- Object at a distance of 786.7828 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.05.
- Field: image heights up to 31.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1522.9647 | -275.3849 | mirror | concave mirror |
| 2 | sphere | infinity | -461.3979 | air | stop |
| 3 | even asphere | 922.8035 | 452.3057 | mirror | concave mirror |
| 4 | sphere | infinity | 95 | air | intermediate image |
| 5 | even asphere | 273.0204 | -218.5016 | mirror | convex mirror |
| 6 | even asphere | 511.132 | 834.1959 | mirror | concave mirror |
| 7 | even asphere | 434.1472 | -326.2172 | mirror | convex mirror |
| 8 | even asphere | 440.9571 | 363.2172 | mirror | concave mirror |
| 9 | sphere | infinity |  |  | image |

There is no glass.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 36.028 | 2.7656E-09 | 1.3237E-14 | 5.6475E-20 | 1.4711E-23 |
| 3 | -3.0142 | 3.2384E-10 | -6.8499E-16 | -1.8748E-20 | 1.0985E-24 |
| 5 | 1.9328 | -1.6611E-08 | -4.9082E-13 | 2.9169E-17 | -3.8673E-27 |
| 6 | -0.12442 | -1.0927E-11 | 2.7712E-16 | -2.0608E-21 | 3.6395E-26 |
| 7 | 8.5377 | -6.9001E-09 | -2.2929E-13 | -8.9645E-18 | -2.1791E-27 |
| 8 | 0.14526 | 3.2069E-11 | 3.3003E-16 | 5.1329E-21 | -1.7296E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.2 |  | 0.002 | printed | text |
| image | paraxial image behind the last surface of the table |  | 363.2172 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the image is sharp on the axis, but in the ring that is used the blur is 10 to 35
  micrometers. A number that acts only there must have a misprint; it could not be found from the
  text. Most likely it is the term C (A8) of the third mirror, printed as 2.9169E-17: with about
  8.1e-18 the blur would be 1.4 micrometers.
- Aperture: the numerical aperture 0.2 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives a ring 2 mm wide with the mean radius 30 mm in the image.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.9 wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
