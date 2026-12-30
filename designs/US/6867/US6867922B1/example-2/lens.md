# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 2

- lens: US6867922B1/example-2
- source: US6867922B1
- example: Numerical Example 2, FIG. 4, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 9 aspheric surfaces correct the rest, so 17 lenses are enough. The lenses are of quartz glass
and calcium fluoride, which keeps the colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602 and CaF2 1.5014.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70 from surface 1.
- Stop: 6.3 behind surface 22, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11 | SiO2 |  |
| 2 | 241.459 | 89.729 | air | asphere |
| 3 | 259.326 | 33.985 | SiO2 |  |
| 4 | -721.262 | 15.736 | air |  |
| 5 | 839.101 | 13.458 | SiO2 | asphere |
| 6 | infinity | 8.787 | air |  |
| 7 | 160.242 | 33.59 | SiO2 |  |
| 8 | 1214.104 | 22.148 | air |  |
| 9 | 129.28 | 19.364 | SiO2 |  |
| 10 | 174.248 | 47.364 | air |  |
| 11 | -141.76 | 11 | SiO2 | asphere |
| 12 | 908.569 | 8.936 | air |  |
| 13 | -164.78 | 11 | SiO2 |  |
| 14 | 93.667 | 21.167 | air |  |
| 15 | -132.458 | 47 | SiO2 | asphere |
| 16 | infinity | 11.171 | air |  |
| 17 | 5830.851 | 43.946 | SiO2 |  |
| 18 | -344.619 | 37.984 | air |  |
| 19 | 568.585 | 30.551 | CaF2 |  |
| 20 | -294.579 | 20.971 | air | asphere |
| 21 | 899.021 | 24.198 | CaF2 |  |
| 22 | -473.709 | 140.955 | air |  |
| 23 | 340.419 | 22.918 | CaF2 | asphere |
| 24 | infinity | 1 | air |  |
| 25 | 228.928 | 31.111 | CaF2 |  |
| 26 | 2033.762 | 1 | air |  |
| 27 | 215.729 | 29.615 | CaF2 | asphere |
| 28 | 745.991 | 1 | air |  |
| 29 | 146.642 | 47 | SiO2 |  |
| 30 | 521.804 | 5.774 | air |  |
| 31 | infinity | 16.697 | SiO2 |  |
| 32 | 1397.306 | 4.364 | air | asphere |
| 33 | -595.584 | 30.479 | SiO2 | asphere |
| 34 | infinity | 35.002 | air |  |

SiO2 is fused silica with the index 1.5602; CaF2 is calcium fluoride with the index 1.5014.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.89977E-08 | 4.468913E-12 | -6.084916E-17 | -3.783704E-22 | 7.421051E-25 |
| 5 | 0 | 9.842755E-09 | 4.892032E-13 | -6.747952E-18 | -8.110711E-22 | 9.181608E-27 |
| 11 | 0 | -1.355522E-07 | 3.00493E-11 | 2.019333E-15 | -6.833401E-19 | 4.876491E-23 |
| 15 | 0 | -7.518484E-08 | -8.479227E-12 | -1.320534E-15 | 6.990086E-20 | -4.950373E-23 |
| 20 | 0 | 1.7596618E-08 | 1.555047E-13 | -4.699964E-19 | -5.339673E-23 | -2.68091E-27 |
| 23 | 0 | -1.206905E-08 | -2.26272E-13 | 9.28445E-18 | 1.832386E-22 | -9.584813E-27 |
| 27 | 0 | 6.500841E-09 | 1.034536E-13 | -1.82833E-17 | -1.247995E-21 | -4.922083E-26 |
| 32 | 0 | -1.844592E-08 | 1.601803E-12 | -8.642931E-16 | -2.787101E-19 | 5.61687E-23 |
| 33 | 0 | 4.100318E-08 | 7.653147E-12 | -2.748195E-15 | 1.526792E-19 | 1.903936E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 35.002 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 6.3 mm behind surface 22, so the stop is taken there.
- Correction: the radius of surface 15 is printed as 132.458, without its minus sign, and the
  distance behind surface 4 as 16.736; 15.736 is used. With both, magnification and length are
  exactly as printed.
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
