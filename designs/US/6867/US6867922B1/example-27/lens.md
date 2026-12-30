# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 27

- lens: US6867922B1/example-27
- source: US6867922B1
- example: Numerical Example 27, FIG. 82, in text.md
- type: lithography, lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 8 aspheric surfaces correct the rest, so 19 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 59.534 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.6 | SiO2 |  |
| 2 | -202.38 | 0.8 | air | asphere |
| 3 | 280.147 | 18.709 | SiO2 |  |
| 4 | -445.924 | 22.855 | air |  |
| 5 | infinity | 18.941 | SiO2 |  |
| 6 | 107.558 | 15.137 | air | asphere |
| 7 | infinity | 11 | SiO2 |  |
| 8 | 106.669 | 39.484 | air | asphere |
| 9 | infinity | 22.061 | SiO2 |  |
| 10 | -180.483 | 0.8 | air | asphere |
| 11 | 187.38 | 24.573 | SiO2 |  |
| 12 | -623.254 | 10 | air |  |
| 13 | 140.566 | 23.964 | SiO2 |  |
| 14 | 107.526 | 29.179 | air |  |
| 15 | -151.972 | 11 | SiO2 |  |
| 16 | 171.516 | 30.143 | air |  |
| 17 | -112.343 | 11 | SiO2 | asphere |
| 18 | infinity | 30.281 | air |  |
| 19 | -435.825 | 46.381 | SiO2 |  |
| 20 | -127 | 0.8 | air |  |
| 21 | 325.622 | 46.741 | SiO2 |  |
| 22 | -410.69 | 0.8 | air |  |
| 23 | 187.578 | 45.209 | SiO2 | asphere |
| 24 | infinity | 46.773 | air |  |
| 25 | -482.595 | 11 | SiO2 |  |
| 26 | 157.836 | 41.196 | air |  |
| 27 | -175.762 | 11 | SiO2 |  |
| 28 | 253.867 | 15.534 | air |  |
| 29 | infinity | 31.669 | air | diaphragm |
| 30 | infinity | 40.31 | SiO2 |  |
| 31 | -213.855 | 1.457 | air | asphere |
| 32 | 794.896 | 33.225 | SiO2 |  |
| 33 | -385.054 | 0.8 | air |  |
| 34 | 308.035 | 38.589 | SiO2 |  |
| 35 | -847.571 | 0.8 | air |  |
| 36 | 145.851 | 47 | SiO2 |  |
| 37 | 284.015 | 70.097 | air |  |
| 38 | 232.327 | 44.283 | SiO2 | asphere |
| 39 | infinity | 30.275 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.441391E-08 | -2.616189E-12 | 9.176226E-17 | -2.861419E-20 | 8.10447E-24 | -7.296145E-28 |
| 6 | 0 | -7.554035E-08 | -8.11344E-12 | 4.32058E-15 | 6.0999E-19 | -1.472017E-22 | 2.367379E-26 |
| 8 | 0 | -1.174998E-07 | 1.010874E-11 | -5.601546E-15 | -5.325149E-19 | 1.095341E-22 | -7.413466E-27 |
| 10 | 0 | -7.107743E-08 | -5.995307E-12 | -3.259545E-16 | 3.02966E-21 | -4.964934E-24 | 2.870385E-28 |
| 17 | 0 | -6.901972E-08 | -6.690174E-12 | -3.236268E-16 | 7.966691E-20 | -2.373952E-23 | 5.464713E-27 |
| 23 | 0 | 3.462617E-10 | 2.376572E-13 | 1.798095E-18 | 4.781755E-22 | -1.877652E-26 | 1.18918E-30 |
| 31 | 0 | 1.055515E-09 | -3.651336E-14 | -1.317019E-18 | 7.398814E-23 | -1.02599E-26 | 6.116071E-31 |
| 38 | 0 | 7.064793E-09 | -9.877785E-12 | -4.240566E-17 | -3.792715E-20 | -1.452718E-24 | 1.117639E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30.275 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the stop.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Magnification, numerical aperture and length are printed in the text for this group of examples.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
