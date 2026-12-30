# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 23

- lens: US6867922B1/example-23
- source: US6867922B1
- example: Numerical Example 23, FIG. 70, in text.md
- type: lithography, lenses
- elements: 15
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
and 7 aspheric surfaces correct the rest, so 15 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 106.385 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18.041 | SiO2 |  |
| 2 | -247.429 | 1 | air |  |
| 3 | 239.985 | 22.003 | SiO2 | asphere |
| 4 | infinity | 68.685 | air |  |
| 5 | infinity | 10.923 | SiO2 |  |
| 6 | 120 | 27.648 | air | asphere |
| 7 | -108.637 | 10.923 | SiO2 |  |
| 8 | 214.504 | 71.415 | air | asphere |
| 9 | infinity | 35.572 | SiO2 |  |
| 10 | -224.08 | 1 | air | asphere |
| 11 | 1433.942 | 38.955 | SiO2 |  |
| 12 | -280 | 1 | air |  |
| 13 | 519.014 | 36.927 | SiO2 |  |
| 14 | -450 | 1 | air |  |
| 15 | 138.532 | 33.304 | SiO2 |  |
| 16 | 294.953 | 39.798 | air |  |
| 17 | infinity | 10.923 | SiO2 |  |
| 18 | 105.077 | 38.26 | air | asphere |
| 19 | -170.288 | 10.923 | SiO2 |  |
| 20 | 148.736 | 65.4 | air |  |
| 21 | infinity | 23.213 | air | diaphragm |
| 22 | infinity | 29.628 | SiO2 |  |
| 23 | -237.93 | 1 | air | asphere |
| 24 | 313.49 | 47.271 | SiO2 |  |
| 25 | -503.041 | 64.62 | air |  |
| 26 | 287.758 | 27.098 | SiO2 | asphere |
| 27 | infinity | 4.702 | air |  |
| 28 | 269.078 | 38.857 | SiO2 |  |
| 29 | -669.791 | 1 | air |  |
| 30 | 129.185 | 33.484 | SiO2 |  |
| 31 | 155.969 | 79.042 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.528207E-08 | 4.96235E-13 | 3.071542E-17 | 3.550497E-21 | -1.267417E-24 | 2.105416E-28 | -9.135087E-33 |
| 6 | 0 | -2.819139E-08 | -9.031712E-12 | -5.50938E-16 | -4.368963E-19 | 1.610697E-22 | -6.691954E-26 | 1.018697E-29 |
| 8 | -0.6736209 | 3.050101E-08 | 4.26254E-12 | -8.45676E-17 | -9.973877E-21 | 2.488445E-23 | -6.291342E-27 | 2.742974E-31 |
| 10 | 0 | -5.618244E-09 | 1.626901E-13 | -7.890662E-18 | -8.409742E-23 | 5.4059E-27 | -1.183796E-30 | 9.723656E-35 |
| 18 | 0 | 2.731662E-08 | -4.745926E-12 | -4.360318E-16 | 2.047793E-20 | -2.603323E-23 | 4.124923E-27 | -4.240206E-31 |
| 23 | 0 | 1.506776E-08 | 2.875274E-14 | 9.782798E-18 | -1.279117E-22 | 1.352392E-26 | -5.887927E-31 | -1.075106E-35 |
| 26 | 0 | -9.390134E-09 | -1.137122E-12 | 1.260621E-17 | -8.405644E-22 | 3.51704E-26 | -1.261846E-30 | 1.403193E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 79.042 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 16 is printed as 294.593. 294.953 is used, with two digits
  exchanged. The image then lies within 0.004 mm of the printed place instead of 0.024. Rays from
  the middle to the edge of the picture then meet within 0.09 micrometers (rms) instead of 0.5. The
  rounding of the table alone gives 0.04.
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
