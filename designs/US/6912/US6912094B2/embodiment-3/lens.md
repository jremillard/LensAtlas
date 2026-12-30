# Lithography lens of quartz glass for 248 nm, NA 0.82

- lens: US6912094B2/embodiment-3
- source: US6912094B2
- example: Third embodiment, Table 3, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.82
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 24 lenses of fused silica and no
mirror. The beam is narrow at only one place and not at two, which makes the lens shorter and saves
glass. Four surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.4 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 53.785 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.205.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1389.219 | 25 | SiO2 |  |
| 2 | 234.167 | 38.998 | air | asphere |
| 3 | -102.435 | 17 | SiO2 |  |
| 4 | 1678.662 | 8.983 | air |  |
| 5 | 6096.345 | 44.509 | SiO2 |  |
| 6 | -197.984 | 1.003 | air |  |
| 7 | -1734.379 | 34.196 | SiO2 |  |
| 8 | -305.392 | 1.011 | air |  |
| 9 | 845.43 | 45.398 | SiO2 |  |
| 10 | -425.259 | 2.389 | air |  |
| 11 | 315.881 | 35.123 | SiO2 |  |
| 12 | 1240.127 | 4.14 | air |  |
| 13 | 377.898 | 36.758 | SiO2 |  |
| 14 | -4217.598 | 1 | air | asphere |
| 15 | 239.656 | 39.372 | SiO2 |  |
| 16 | 1227.71 | 38.926 | air |  |
| 17 | 1415.772 | 21.03 | SiO2 |  |
| 18 | 199.038 | 28.658 | air |  |
| 19 | -233.226 | 16.799 | SiO2 |  |
| 20 | 136.28 | 29.897 | air |  |
| 21 | 11572.716 | 48.062 | SiO2 |  |
| 22 | 4005.56 | 19.859 | air | asphere |
| 23 | -147.265 | 17 | SiO2 |  |
| 24 | 288.349 | 21.528 | air |  |
| 25 | -1136.286 | 20.564 | SiO2 |  |
| 26 | 460.382 | 13.073 | air |  |
| 27 | 13964.94 | 34.001 | SiO2 |  |
| 28 | -238.368 | 5.343 | air |  |
| 29 | 7900.267 | 35.691 | SiO2 |  |
| 30 | -303.283 | 10.205 | air |  |
| 31 | 281.108 | 51.587 | SiO2 |  |
| 32 | -1499.268 | 40.58 | air |  |
| 33 | -1199.144 | 17 | SiO2 |  |
| 34 | 249.77 | 41 | air |  |
| 35 | infinity | 0.919 | air | stop |
| 36 | 495.786 | 37.966 | SiO2 |  |
| 37 | -1137.747 | 15.324 | air |  |
| 38 | -2097.155 | 36.793 | SiO2 |  |
| 39 | -367.624 | 1 | air |  |
| 40 | 230 | 40.103 | SiO2 |  |
| 41 | 413.404 | 1 | air |  |
| 42 | 234.229 | 41.871 | SiO2 |  |
| 43 | 803.282 | 3.792 | air |  |
| 44 | 154.591 | 45.408 | SiO2 |  |
| 45 | 395.911 | 7.175 | air | asphere |
| 46 | 138.759 | 47.541 | SiO2 |  |
| 47 | 261.54 | 10.75 | air |  |
| 48 | -2223.234 | 49.636 | SiO2 |  |
| 49 | -1482.603 | 11.251 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.22769E-07 | 3.91902E-12 | -1.54573E-16 | 5.81458E-21 | 0 | 0 |
| 14 | 0 | 5.48518E-09 | -3.71287E-14 | -6.54689E-19 | 1.54179E-23 | 0 | 0 |
| 22 | 0 | 2.48721E-08 | -2.70011E-12 | -1.40184E-16 | -2.90417E-21 | 0 | 0 |
| 45 | 0 | 4.78408E-09 | 2.28738E-14 | -8.67747E-18 | 1.63825E-22 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.82 |  | 0.0082 | printed | text |
| image | paraxial image behind the last surface of the table |  | 11.251 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term C8 (A8) of the aspheric surface 2 is printed as 1.54573e-16. -1.54573e-16 is
  used. Light from the edge of the field shows it: as printed the blur in the image is 77
  micrometers there, with this value 0.1 micrometer.
- Aperture: the numerical aperture 0.82 at the image is printed. The one at the object is this times
  the magnification.
- Field: the image circle has a radius of 13.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
