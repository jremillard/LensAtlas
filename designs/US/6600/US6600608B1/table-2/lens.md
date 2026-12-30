# Lithography lens with two pierced mirrors and two images for 157 nm, 5 times smaller, NA 0.75

- lens: US6600608B1/table-2
- source: US6600608B1
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 28
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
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

- Object at a distance of 34 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 11.88.
- Image: surface 67, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 170.721 | 15 | CaF2 |  |
| 2 | sphere | 183.404 | 70.512 | air |  |
| 3 | sphere | -88.583 | 10 | CaF2 |  |
| 4 | sphere | -109.418 | 0.097 | air |  |
| 5 | sphere | 489.985 | 31.998 | CaF2 |  |
| 6 | sphere | -223.861 | 105.847 | air |  |
| 7 | sphere | 211.214 | 18 | CaF2 |  |
| 8 | sphere | 1008.7 | 132.111 | air |  |
| 9 | even asphere | 98.261 | 7 | CaF2 |  |
| 10 | sphere | 75.231 | 9.337 | air |  |
| 11 | sphere | infinity | 6.429 | air | OD |
| 12 | sphere | -105.403 | 28.061 | CaF2 |  |
| 13 | sphere | -103.952 | 1 | air |  |
| 14 | sphere | 2546.4 | 21.782 | CaF2 |  |
| 15 | sphere | -129.85 | 1 | air |  |
| 16 | sphere | 459.497 | 25.167 | CaF2 |  |
| 17 | sphere | -117.119 | 1 | air |  |
| 18 | even asphere | 76.297 | 7 | CaF2 |  |
| 19 | sphere | 52.636 | 5.014 | air |  |
| 20 | sphere | 60.098 | 27.883 | CaF2 |  |
| 21 | sphere | -254.989 | 1 | air |  |
| 22 | sphere | 158.48 | 18.301 | CaF2 |  |
| 23 | sphere | -1889.6 | 19.412 | air |  |
| 24 | sphere | infinity | -4.449 | air | image |
| 25 | sphere | infinity | 11.198 | air | opening of M2 |
| 26 | sphere | 249.698 | 11.5 | CaF2 |  |
| 27 | sphere | 141.621 | 95.251 | air |  |
| 28 | sphere | -146.113 | 11.5 | CaF2 |  |
| 29 | sphere | -279.951 | 14.507 | air |  |
| 30 | even asphere | -195.876 | -14.507 | mirror | concave mirror M1 |
| 31 | sphere | -279.951 | -11.5 | CaF2 |  |
| 32 | sphere | -146.113 | -95.251 | air |  |
| 33 | sphere | 141.621 | -11.5 | CaF2 |  |
| 34 | sphere | 249.698 | -11.198 | air |  |
| 35 | even asphere | 198.917 | 11.198 | mirror | concave mirror M2 |
| 36 | sphere | 249.698 | 11.5 | CaF2 |  |
| 37 | sphere | 141.621 | 95.251 | air |  |
| 38 | sphere | -146.113 | 11.5 | CaF2 |  |
| 39 | sphere | -279.951 | 14.507 | air |  |
| 40 | sphere | infinity | 27.988 | air | opening of M1 |
| 41 | sphere | -29.245 | 26.188 | CaF2 |  |
| 42 | sphere | -38.617 | 1 | air |  |
| 43 | sphere | -212.943 | 16.904 | CaF2 |  |
| 44 | sphere | -108.498 | 1 | air |  |
| 45 | sphere | -1195.7 | 19 | CaF2 |  |
| 46 | sphere | -186.309 | 1 | air |  |
| 47 | sphere | 397.28 | 24 | CaF2 |  |
| 48 | sphere | -447.1 | 40.123 | air |  |
| 49 | sphere | 184.325 | 28 | CaF2 |  |
| 50 | sphere | -5827 | 1 | air |  |
| 51 | sphere | 94.479 | 15 | CaF2 |  |
| 52 | sphere | 73.235 | 52.49 | air |  |
| 53 | sphere | -84.776 | 10 | CaF2 |  |
| 54 | sphere | -134.685 | 0.997 | air |  |
| 55 | sphere | 548.32 | 30 | CaF2 |  |
| 56 | sphere | -202.022 | 1.37 | air |  |
| 57 | sphere | 244.314 | 24 | CaF2 |  |
| 58 | sphere | -390.876 | 9.997 | air |  |
| 59 | sphere | -154.779 | 26.099 | CaF2 |  |
| 60 | sphere | -221.429 | 1 | air |  |
| 61 | sphere | 170.308 | 27 | CaF2 |  |
| 62 | sphere | 5689 | 1 | air |  |
| 63 | sphere | 82.493 | 29.706 | CaF2 |  |
| 64 | sphere | 66.456 | 1 | air |  |
| 65 | sphere | 38.604 | 31.198 | CaF2 |  |
| 66 | sphere | 74.002 | 16.468 | air |  |
| 67 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55971. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -1.9059E-07 | 5.2904E-10 | -2.9602E-13 | 2.9727E-16 | -3.3981E-19 | 3.3504E-23 |
| 18 | 0 | -2.7436E-07 | -1.1707E-12 | -1.1841E-14 | 1.8131E-17 | -7.5053E-21 | 1.3749E-24 |
| 30 | 0 | 1.9405E-09 | 9.5605E-14 | -2.691E-17 | 5.9514E-23 | -7.7031E-26 | 1.8364E-30 |
| 35 | 0 | 3.291E-09 | 1.4964E-13 | -1.2351E-17 | 2.4844E-21 | -1.9615E-25 | 6.7644E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 16.468 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the image is not as sharp as it must be: the blur is about 10 micrometers in the whole
  field. A number must have a misprint; it could not be found from the text.
- Stop: the table has a disk that covers the middle of the beam (OD, radius 6.75 mm), not the stop.
- Correction: the term AS2 of surface 209 is printed as -1.9059e-17. Only -1.9059e-07 works.
- The table lists the lenses and mirrors once. The light goes through the opening of the mirror M2
  and two lenses to the mirror M1, back through both lenses to M2, and forward again through both
  lenses and the opening of M1. All passes are written out here, and with this order magnification,
  image and path difference are right.
- The planes at the images and the openings are helper rows.
- The table prints the glass index only for the first example. It is used for both.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest image height is printed.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.1
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text says that the lens is telecentric on both sides. With the stop at surface 11 the
  middle rays reach the image nearly straight, so that is the best guess.
