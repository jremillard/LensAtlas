# Lithography lens with two pierced mirrors for 193 nm, NA 0.7

- lens: US6631036B2/table-1
- source: US6631036B2
- example: Table 1, FIG. 1, in text.md
- type: lithography, mirrors and lenses
- elements: 30
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.19338
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The first part has two
concave mirrors with a hole in the middle, which face each other as in a microscope objective with
mirrors. It makes an image, and a second part of lenses only focuses it on the wafer. The middle of
the beam is lost at the holes. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.38 nm, the wavelength of the patent: SiO2 1.56006.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 22.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.5.
- Image: surface 61, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -152.31391 | 9.367 | SiO2 |  |
| 2 | sphere | -934.28326 | 17.0479 | air |  |
| 3 | sphere | -258.50662 | 17.9979 | SiO2 |  |
| 4 | sphere | -144.13579 | 1.5242 | air |  |
| 5 | sphere | 154.21865 | 34.9172 | SiO2 |  |
| 6 | sphere | -1044.16454 | 50.7402 | air |  |
| 7 | sphere | -368.80081 | 10.1606 | SiO2 |  |
| 8 | sphere | 238.39923 | 2.8591 | air |  |
| 9 | sphere | 138.64466 | 18.7404 | SiO2 |  |
| 10 | sphere | 312.00878 | 44.3518 | air |  |
| 11 | sphere | -122.26492 | 12.8011 | SiO2 |  |
| 12 | sphere | -126.81758 | 23.6934 | air |  |
| 13 | sphere | 177.4768 | 19.3377 | SiO2 |  |
| 14 | sphere | 11788.39412 | 15.9136 | air |  |
| 15 | sphere | -172.90112 | 7.5815 | SiO2 |  |
| 16 | sphere | 295.0257 | 40.3349 | air |  |
| 17 | sphere | 149.52872 | 16.3659 | SiO2 |  |
| 18 | sphere | 134.69462 | 72.7792 | air |  |
| 19 | sphere | -79.93868 | 10.3887 | SiO2 |  |
| 20 | sphere | -1129.04446 | 361 | air |  |
| 21 | even asphere | -981.42317 | -295 | mirror | concave mirror |
| 22 | sphere | infinity | -215 | air | stop |
| 23 | even asphere | 1113.03904 | 500.6296 | mirror | concave mirror |
| 24 | sphere | 226.6031 | 8.2622 | SiO2 |  |
| 25 | sphere | 68.17289 | 114.8808 | air |  |
| 26 | sphere | -91.6603 | 20.985 | SiO2 |  |
| 27 | sphere | -111.26948 | 4.244 | air |  |
| 28 | sphere | -1008.42184 | 16.6387 | SiO2 |  |
| 29 | sphere | -119.24333 | 127.0374 | air |  |
| 30 | sphere | -105.29899 | 8.729 | SiO2 |  |
| 31 | sphere | -151.29067 | 0.0532 | air |  |
| 32 | sphere | 6408.14692 | 13.0429 | SiO2 |  |
| 33 | sphere | -304.404 | 26.5391 | air |  |
| 34 | sphere | 115.05002 | 19.9112 | SiO2 |  |
| 35 | sphere | 113.02003 | 18.2856 | air |  |
| 36 | sphere | 480.50139 | 16.6611 | SiO2 |  |
| 37 | sphere | -425.21265 | 25.4688 | air |  |
| 38 | sphere | -154.46333 | 14.1991 | SiO2 |  |
| 39 | sphere | -240.64362 | 8.7927 | air |  |
| 40 | sphere | 289.04838 | 24.5556 | SiO2 |  |
| 41 | sphere | -469.5316 | 22.0894 | air |  |
| 42 | sphere | -127.91442 | 14.2424 | SiO2 |  |
| 43 | sphere | -179.26273 | 67.4834 | air |  |
| 44 | sphere | 4904.05552 | 29.6764 | SiO2 |  |
| 45 | sphere | -179.72857 | 8.1164 | air |  |
| 46 | sphere | -152.96898 | 13.7764 | SiO2 |  |
| 47 | sphere | -203.54702 | 12.9619 | air |  |
| 48 | sphere | -127.62811 | 14.1864 | SiO2 |  |
| 49 | sphere | -139.16594 | 0.4118 | air |  |
| 50 | sphere | infinity | 8 | SiO2 |  |
| 51 | sphere | infinity | 4 | air |  |
| 52 | sphere | infinity | 0.0001 | air |  |
| 53 | sphere | 121.70233 | 15.3662 | SiO2 |  |
| 54 | sphere | 109.92284 | 36.1371 | air |  |
| 55 | sphere | 219.24113 | 30.1687 | SiO2 |  |
| 56 | sphere | -303.4176 | 31.5237 | air |  |
| 57 | sphere | 73.58279 | 65.3446 | SiO2 |  |
| 58 | sphere | 43.81552 | 3.1551 | air |  |
| 59 | sphere | 41.37557 | 28.5961 | SiO2 |  |
| 60 | sphere | 604.7733 | 8.6625 | air |  |
| 61 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56006. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 21 | -1 | -1.9848605E-11 | -8.4715921E-17 | -1.3387343E-22 | 1.3839731E-28 | 1.7162287E-33 | 4.8454645E-39 | -3.3053653E-45 |
| 23 | -1 | 1.6864605E-11 | -4.4304487E-17 | -1.5039086E-22 | 2.5301236E-28 | -7.1050165E-36 | -2.3458802E-39 | 3.7124535E-44 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 8.6625 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is missing in the text of the table. With 30 mm the magnification is 0.2500
  and the light on the axis meets in one point, with 20 or 40 mm it is 30 wavelengths off. So 30 is
  taken.
- Correction: the last distance is printed as .6625. The table gives 8.661, so the first digit is
  lost and 8.6625 is taken.
- The mirrors follow the formula h²/(2R) + c1 h⁴ + ..., a parabola with extra terms, so K is -1.
- The index of quartz glass is not printed. 1.56006 at 193.38 nm, measured against the gas between
  the lenses, is used, because the image is sharpest with it: a blur of 0.1 micrometer everywhere in
  the field. With 1.56029, the usual value at 193.30 nm, it would be up to 2 micrometers.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the image diameter, 27 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
