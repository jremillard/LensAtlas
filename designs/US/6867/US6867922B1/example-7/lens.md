# Lithography lens for 248 nm, NA 0.65, 4 times smaller, example 7

- lens: US6867922B1/example-7
- source: US6867922B1
- example: Numerical Example 7, FIG. 19, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.248
- reading: AI

## Description

A four times reducing lens for making chips, by Canon. Strong negative groups keep the image flat,
and 2 aspheric surfaces correct the rest, so 27 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248 nm, the wavelength of the patent: SiO2 1.5085.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 93.869 from surface 1.
- Stop: 11.7 behind surface 34, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 685.809 | 16.517 | SiO2 |  |
| 2 | -441.006 | 0.1 | air |  |
| 3 | 397.311 | 18.226 | SiO2 |  |
| 4 | -571.011 | 0.138 | air |  |
| 5 | 266.971 | 21.856 | SiO2 |  |
| 6 | -5608.095 | 11.732 | air |  |
| 7 | 305.5587 | 27.236 | SiO2 |  |
| 8 | 99.728 | 17.46 | air |  |
| 9 | 114008.101 | 14.287 | SiO2 |  |
| 10 | 111.532 | 24.508 | air | asphere |
| 11 | -203.639 | 11 | SiO2 | asphere |
| 12 | 262.585 | 19.913 | air |  |
| 13 | -149.765 | 11 | SiO2 |  |
| 14 | -603.441 | 12.966 | air |  |
| 15 | -250.839 | 15.788 | SiO2 |  |
| 16 | -170.46 | 2.11 | air |  |
| 17 | 2105.855 | 28.463 | SiO2 |  |
| 18 | -226.097 | 3.907 | air |  |
| 19 | 1676.122 | 25.733 | SiO2 |  |
| 20 | -328.306 | 0.1 | air |  |
| 21 | 576.425 | 26.582 | SiO2 |  |
| 22 | -512.315 | 3.154 | air |  |
| 23 | 215.803 | 31.871 | SiO2 |  |
| 24 | -4089.312 | 0.294 | air |  |
| 25 | 243.97 | 33.267 | SiO2 |  |
| 26 | 143.075 | 8.148 | air |  |
| 27 | 196.795 | 11.8 | SiO2 |  |
| 28 | 139.205 | 30.93 | air |  |
| 29 | -219.681 | 11.8 | SiO2 |  |
| 30 | 211.178 | 32.392 | air |  |
| 31 | -136.079 | 11.8 | SiO2 |  |
| 32 | 1362.342 | 39.669 | air |  |
| 33 | -486.992 | 20.686 | SiO2 |  |
| 34 | -227.41 | 44.612 | air |  |
| 35 | 13247.358 | 34.699 | SiO2 |  |
| 36 | -270.597 | 0.1 | air |  |
| 37 | 790.036 | 26.195 | SiO2 |  |
| 38 | -869.446 | 0.1 | air |  |
| 39 | 518.02 | 33.193 | SiO2 |  |
| 40 | -790.408 | 16.284 | air |  |
| 41 | -327.775 | 25 | SiO2 |  |
| 42 | -444.896 | 0.1 | air |  |
| 43 | 266.574 | 36.001 | SiO2 |  |
| 44 | 5487.547 | 0.1 | air |  |
| 45 | 147.257 | 35.23 | SiO2 |  |
| 46 | 313.243 | 0.1 | air |  |
| 47 | 140.928 | 22.653 | SiO2 |  |
| 48 | 215.247 | 10.541 | air |  |
| 49 | 430.568 | 11 | SiO2 |  |
| 50 | 84.708 | 26.961 | air |  |
| 51 | 93.991 | 25.87 | SiO2 |  |
| 52 | 862.356 | 9.5 | air |  |
| 53 | -991.884 | 24.29 | SiO2 |  |
| 54 | -731.263 | 28.169 | air |  |

SiO2 is fused silica with the index 1.5085.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | -0.2717797 | -2.885201E-08 | -6.026619E-13 | -2.918385E-15 | 1.725616E-18 | -5.375995E-22 | 7.517989E-26 |
| 11 | 1.419563 | -1.16749E-08 | 4.04558E-12 | -3.781544E-15 | 2.436852E-18 | -8.052113E-22 | 1.108873E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 28.169 | mm | 0.192 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 11.7 mm behind surface 34, so the stop is taken there.
- Correction: the radius of surface 7 is printed as 3055.587; 305.5587 is used (decimal point). With
  it the path difference falls from 75 waves to 0.2. The length is still 0.16 mm shorter than
  printed, so a small misprint may be left.
- The last thickness is not printed. It is the printed length of 1050 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
