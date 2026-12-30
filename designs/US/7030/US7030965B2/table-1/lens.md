# Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.7

- lens: US7030965B2/table-1
- source: US7030965B2
- example: First embodiment, Table (1), FIG. 4, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 16 lenses are of calcium fluoride and stand on one straight axis; 12 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.582058 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.175.
- Field: image heights up to 17.
- Image: surface 42, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -209.99497 | 24.525484 | CaF2 |  |
| 2 | even asphere | -166.93294 | 2.218319 | air |  |
| 3 | sphere | -155.66573 | 15.657738 | CaF2 |  |
| 4 | even asphere | -112.14862 | 222.368536 | air |  |
| 5 | sphere | -137.10069 | 10.6875 | CaF2 |  |
| 6 | sphere | -297.35521 | 5.164034 | air |  |
| 7 | sphere | -230.99151 | -5.164034 | mirror | concave mirror |
| 8 | sphere | -297.35521 | -10.6875 | CaF2 |  |
| 9 | sphere | -137.10069 | -202.268536 | air |  |
| 10 | sphere | 9031.77704 | 238.12007 | mirror | concave mirror |
| 11 | even asphere | -476.24503 | 35.519322 | CaF2 |  |
| 12 | sphere | -183.40344 | 1 | air |  |
| 13 | even asphere | 232.87955 | 33.691524 | CaF2 |  |
| 14 | sphere | -6107.18575 | 1 | air |  |
| 15 | sphere | 296.13333 | 25.457233 | CaF2 |  |
| 16 | even asphere | 365.41518 | 301.171316 | air |  |
| 17 | sphere | -2848.3383 | -261.483816 | mirror | concave mirror |
| 18 | sphere | 165.31377 | -10.6875 | CaF2 |  |
| 19 | sphere | 383.7024 | -5 | air |  |
| 20 | sphere | 255.80102 | 5 | mirror | concave mirror |
| 21 | sphere | 383.7024 | 10.6875 | CaF2 |  |
| 22 | sphere | 165.31377 | 281.483816 | air |  |
| 23 | even asphere | 896.07542 | 60.560876 | CaF2 |  |
| 24 | sphere | -133.4687 | 19.157687 | air |  |
| 25 | sphere | -130.23246 | 70 | CaF2 |  |
| 26 | even asphere | -151.76418 | 175.887352 | air |  |
| 27 | even asphere | 132.53655 | 15 | CaF2 |  |
| 28 | sphere | 94.29966 | 25.759223 | air |  |
| 29 | sphere | 104.80691 | 17.096377 | CaF2 |  |
| 30 | even asphere | 291.29374 | 30.716267 | air |  |
| 31 | sphere | infinity | 6.113832 | air | diaphragm |
| 32 | even asphere | -426.893 | 18.954117 | CaF2 |  |
| 33 | sphere | -107.18535 | 14.684919 | air |  |
| 34 | sphere | 152.17692 | 18.992313 | CaF2 |  |
| 35 | sphere | 2173.98608 | 1 | air |  |
| 36 | sphere | 84.63119 | 31.851802 | CaF2 |  |
| 37 | even asphere | 383.82672 | 1.072291 | air |  |
| 38 | sphere | 262.82386 | 15.136062 | CaF2 |  |
| 39 | sphere | -676.46385 | 1 | air |  |
| 40 | sphere | 80.48028 | 37.973817 | CaF2 |  |
| 41 | even asphere | -2872.34135 | 6 | air |  |
| 42 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.91653E-07 | 6.88361E-12 | -1.73883E-16 | 1.14644E-19 |
| 4 | 0 | 2.45562E-07 | 9.3752E-12 | -1.2138E-15 | 6.19768E-20 |
| 11 | 0 | -3.1789E-08 | -3.50349E-12 | 5.49441E-16 | -1.85236E-20 |
| 13 | 0 | 2.74807E-08 | -2.8071E-12 | -9.90831E-17 | -7.64627E-21 |
| 16 | 0 | 5.0738E-08 | -7.97166E-12 | -6.93684E-17 | 7.61192E-21 |
| 23 | 0 | -1.24616E-07 | 2.45376E-11 | -4.36363E-15 | 1.65599E-19 |
| 26 | 0 | -6.52972E-08 | 1.17653E-11 | -1.07028E-15 | 6.13946E-20 |
| 27 | 0 | -2.72313E-08 | -5.17344E-12 | -9.04051E-16 | -6.01541E-20 |
| 30 | 0 | 3.03099E-07 | 1.57674E-11 | 1.368E-15 | 2.31671E-19 |
| 32 | 0 | -1.61006E-07 | 1.18724E-11 | 7.90687E-16 | 2.71051E-20 |
| 37 | 0 | 8.94445E-08 | 7.28182E-11 | -8.86021E-15 | 1.08877E-18 |
| 41 | 0 | 6.77633E-07 | -3.77321E-10 | 1.03549E-13 | 2.27795E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the aperture stop.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 22 x 5 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
