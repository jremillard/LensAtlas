# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 14

- lens: US6867922B1/example-14
- source: US6867922B1
- example: Numerical Example 14, FIG. 40, in text.md
- type: lithography, lenses
- elements: 22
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
and 4 aspheric surfaces correct the rest, so 22 lenses are enough. The lenses are of quartz glass
and calcium fluoride, which keeps the colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602 and CaF2 1.5014.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 90.862 from surface 1.
- Stop: 1.6 behind surface 30, calculated.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -370.53 | 21.483 | SiO2 |  |
| 2 | -142.32 | 0.7 | air |  |
| 3 | 254.109 | 40.989 | SiO2 | asphere |
| 4 | -491.334 | 0.7 | air |  |
| 5 | 671.37 | 13.168 | SiO2 |  |
| 6 | 120.679 | 17.806 | air |  |
| 7 | -2878.732 | 11 | SiO2 |  |
| 8 | 207.692 | 19.442 | air | asphere |
| 9 | -226.107 | 11 | SiO2 |  |
| 10 | 598.193 | 36.591 | air |  |
| 11 | 1696.365 | 30.694 | SiO2 |  |
| 12 | -178.497 | 0.7 | air |  |
| 13 | 512.692 | 34.956 | SiO2 | asphere |
| 14 | -214.839 | 0.7 | air |  |
| 15 | 100.024 | 44.492 | SiO2 |  |
| 16 | 83.268 | 29.872 | air |  |
| 17 | -685.024 | 11 | SiO2 |  |
| 18 | 115.416 | 28.694 | air |  |
| 19 | -106.31 | 11 | SiO2 |  |
| 20 | 318.691 | 24.612 | air |  |
| 21 | 583.818 | 26.017 | SiO2 |  |
| 22 | -187.014 | 0.7 | air |  |
| 23 | 389.332 | 23.3 | SiO2 |  |
| 24 | -331.767 | 0.7 | air |  |
| 25 | 251.245 | 23.158 | SiO2 |  |
| 26 | -527.903 | 8.754 | air |  |
| 27 | -253.401 | 11 | SiO2 |  |
| 28 | 235.832 | 31.681 | air |  |
| 29 | -131.657 | 11 | SiO2 |  |
| 30 | 873.306 | 18.89 | air |  |
| 31 | -516.228 | 44.528 | CaF2 |  |
| 32 | -194.523 | 21.344 | air |  |
| 33 | 1486.546 | 45.31 | CaF2 |  |
| 34 | -226.607 | 11.999 | air |  |
| 35 | 441.694 | 35.011 | CaF2 |  |
| 36 | -629.429 | 0.7 | air |  |
| 37 | 135.24 | 46.482 | CaF2 |  |
| 38 | 450.927 | 0.7 | air |  |
| 39 | 120.725 | 28.158 | SiO2 |  |
| 40 | 189.713 | 16.567 | air |  |
| 41 | 1257.096 | 31.621 | SiO2 |  |
| 42 | 76.1 | 3.049 | air |  |
| 43 | 80 | 47 | SiO2 | asphere |
| 44 | 820.473 | 31.87 | air |  |

SiO2 is fused silica with the index 1.5602; CaF2 is calcium fluoride with the index 1.5014.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -9.872706 | 6.624928E-08 | -9.29237E-12 | 3.284321E-16 | -3.612644E-20 | 5.160574E-24 | -2.667799E-28 |
| 8 | 1.812763 | 1.1075E-07 | -1.441387E-11 | -1.675187E-15 | -4.421521E-20 | 4.516444E-23 | -3.633179E-27 |
| 13 | -4.06755 | 1.555436E-08 | -7.163034E-13 | -1.829797E-17 | 3.589327E-22 | 8.977418E-26 | -3.648511E-30 |
| 43 | 0.01776067 | -6.163923E-08 | -6.499724E-12 | -8.076654E-16 | 8.476241E-20 | -3.474625E-23 | 4.982009E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 31.87 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. The text says that the lenses are
  telecentric on the side of the wafer. A ray that arrives parallel to the axis was traced back from
  the wafer. It crosses the axis 1.6 mm behind surface 30, so the stop is taken there.
- Correction: for surface 13 the constant E is printed as -8.977418e-026, with a minus sign.
  +8.977418E-26 is used. Rays from the middle to the edge of the picture then meet within 0.4
  micrometers (rms) instead of 29. The rounding of the table alone gives 0.03. So a small misprint
  may be left.
- One index is misread in the text (1.55020 for 1.56020).
- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.05 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
