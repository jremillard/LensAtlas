# Lithography lens with two pierced mirrors and two images for 157 nm, 6 times smaller, NA 0.75

- lens: US6600608B1/table-1
- source: US6600608B1
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 28
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.166667
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reducing lens for wafer steppers and scanners, by Carl Zeiss. A first group of lenses makes an
image in the opening of a concave mirror. Two concave mirrors that face each other, with two lenses
between them, make a second image in the opening of the other mirror. A last group of lenses focuses
it on the wafer. Everything stands on one axis. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.55971.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 41.365 from surface 1.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Numerical aperture at the object 0.125.
- Field: image heights up to 9.2.
- Image: surface 66, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 207.804 | 15 | CaF2 |  |
| 2 | sphere | 7154 | 85.706 | air |  |
| 3 | sphere | -148.152 | 10 | CaF2 |  |
| 4 | sphere | -480.523 | 27.979 | air |  |
| 5 | sphere | 275.46 | 21 | CaF2 |  |
| 6 | sphere | -420.424 | 18.169 | air |  |
| 7 | sphere | 91.68 | 20 | CaF2 |  |
| 8 | sphere | 231.534 | 102.963 | air |  |
| 9 | even asphere | -62.1 | 5 | CaF2 |  |
| 10 | sphere | 551.104 | 10.065 | air |  |
| 11 | sphere | -77.91 | 9 | CaF2 |  |
| 12 | sphere | -47.566 | 1 | air |  |
| 13 | sphere | -281.444 | 12.5 | CaF2 |  |
| 14 | sphere | -83.966 | 1 | air |  |
| 15 | sphere | -1256.9 | 17 | CaF2 |  |
| 16 | sphere | -69.116 | 1 | air |  |
| 17 | sphere | 99.668 | 7 | CaF2 |  |
| 18 | sphere | 60.79 | 0.978 | air |  |
| 19 | sphere | 63.022 | 18 | CaF2 |  |
| 20 | sphere | -177.094 | 1 | air |  |
| 21 | sphere | 65.632 | 5 | CaF2 |  |
| 22 | sphere | 43.522 | 9.388 | air |  |
| 23 | sphere | 44.597 | 7 | CaF2 |  |
| 24 | sphere | 115.69 | 20.474 | air |  |
| 25 | sphere | infinity | -5.072 | air | image |
| 26 | sphere | infinity | 16.14 | air | opening of M2 |
| 27 | sphere | 349.084 | 11.5 | CaF2 |  |
| 28 | sphere | 150.213 | 131.449 | air |  |
| 29 | sphere | -163.77 | 11.5 | CaF2 |  |
| 30 | sphere | -381.158 | 17.158 | air |  |
| 31 | even asphere | -228.356 | -17.158 | mirror | concave mirror M1 |
| 32 | sphere | -381.158 | -11.5 | CaF2 |  |
| 33 | sphere | -163.77 | -131.449 | air |  |
| 34 | sphere | 150.213 | -11.5 | CaF2 |  |
| 35 | sphere | 349.084 | -16.14 | air |  |
| 36 | even asphere | 220.905 | 16.14 | mirror | concave mirror M2 |
| 37 | sphere | 349.084 | 11.5 | CaF2 |  |
| 38 | sphere | 150.213 | 131.449 | air |  |
| 39 | sphere | -163.77 | 11.5 | CaF2 |  |
| 40 | sphere | -381.158 | 17.158 | air |  |
| 41 | sphere | infinity | 44.1656 | air | opening of M1 |
| 42 | sphere | -42.092 | 21.059 | CaF2 |  |
| 43 | sphere | -51.728 | 1 | air |  |
| 44 | sphere | -194.937 | 18 | CaF2 |  |
| 45 | sphere | -113.392 | 1 | air |  |
| 46 | sphere | -1132 | 18 | CaF2 |  |
| 47 | sphere | -193.134 | 1 | air |  |
| 48 | sphere | 458.425 | 18 | CaF2 |  |
| 49 | sphere | -386.456 | 93.349 | air |  |
| 50 | sphere | 171.069 | 27.16 | CaF2 |  |
| 51 | sphere | -1302.6 | 1 | air |  |
| 52 | sphere | 115.683 | 12.796 | CaF2 |  |
| 53 | sphere | 79.902 | 53.335 | air |  |
| 54 | sphere | -108.436 | 37.18 | CaF2 |  |
| 55 | sphere | -140.231 | 1 | air |  |
| 56 | sphere | 171.662 | 24 | CaF2 |  |
| 57 | sphere | -1877 | 29.921 | air |  |
| 58 | sphere | -118.76 | 37.456 | CaF2 |  |
| 59 | sphere | -131.389 | 1 | air |  |
| 60 | sphere | 153.982 | 21 | CaF2 |  |
| 61 | sphere | 1445.6 | 1.049 | air |  |
| 62 | sphere | 72.396 | 20.001 | CaF2 |  |
| 63 | sphere | 76.113 | 1 | air |  |
| 64 | sphere | 53.654 | 49.996 | CaF2 |  |
| 65 | sphere | 69.967 | 16.341 | air |  |
| 66 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55971. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -1.688E-06 | 1.5172E-10 | -1.1366E-12 | 1.305E-16 | 1.7402E-18 | -2.4094E-21 |
| 31 | 0 | -2.1332E-09 | -1.157E-13 | -2.4958E-18 | 2.735E-23 | -7.4436E-27 | 1.5059E-31 |
| 36 | 0 | 1.7841E-09 | 6.8616E-14 | 3.6976E-18 | 5.2619E-23 | -2.331E-27 | 2.8845E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.166667 |  | 0.000667 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 16.341 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the image is sharp on the axis, but the blur grows from 1 micrometer to 16 at the edge
  of the field. A number that acts only there must have a misprint; it could not be found from the
  text. Most likely it is the distance behind surface 8, printed as 102.963: with about 103.72 the
  blur would be below 1 micrometer.
- Stop: the text says that a mask for the lost middle of the beam should stand at the pupil (the
  aperture plane) just in front of surface 9. So this surface is taken.
- The distance from the last lens in front of the mirror M1 to surface 29 is missing. With 44.1656
  mm the image is at the printed 16.341, the magnification is 1/6 and the path difference is below
  half a wavelength. So it is taken.
- The table lists the lenses and mirrors once. The light goes through the opening of the mirror M2
  and two lenses to the mirror M1, back through both lenses to M2, and forward again through both
  lenses and the opening of M1. All passes are written out here, and with this order magnification,
  image and path difference are right.
- The planes at the images and the openings are helper rows.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the image field diameter of 18.4 mm is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
