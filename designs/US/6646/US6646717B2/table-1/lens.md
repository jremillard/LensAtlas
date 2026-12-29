# Aspheric lithography lens for 193 nm, NA 0.65

- lens: US6646717B2/table-1
- source: US6646717B2
- example: Table 1, FIG. 7, in text.md
- type: lithography, lenses
- elements: 16
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Canon. All lenses are of fused silica
and seven surfaces are aspheric, five of them in front of the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.4 from surface 1.
- Stop: surface 19.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.483 | SiO2 |  |
| 2 | -234.177 | 32.837 | air | asphere |
| 3 | -217.725 | 11 | SiO2 | asphere |
| 4 | 417.996 | 33.85 | air |  |
| 5 | infinity | 22.468 | SiO2 |  |
| 6 | -187.357 | 0.7 | air |  |
| 7 | 146.365 | 26.864 | SiO2 | asphere |
| 8 | 2044.655 | 74.989 | air |  |
| 9 | -217.939 | 11 | SiO2 |  |
| 10 | 218.942 | 19.185 | air |  |
| 11 | -111.2 | 11 | SiO2 | asphere |
| 12 | 162.388 | 83.304 | air |  |
| 13 | 4095.07 | 42.51 | SiO2 |  |
| 14 | -165 | 0.7 | air |  |
| 15 | 203.723 | 45.798 | SiO2 |  |
| 16 | -760.044 | 82.34 | air |  |
| 17 | -193.459 | 11 | SiO2 | asphere |
| 18 | 188.694 | 20.034 | air |  |
| 19 | infinity | 68.08 | air |  |
| 20 | -2875.458 | 19.965 | SiO2 |  |
| 21 | -387.83 | 0.7 | air |  |
| 22 | 366.325 | 37.399 | SiO2 |  |
| 23 | -613.82 | 45.002 | air | asphere |
| 24 | 243.386 | 40.478 | SiO2 |  |
| 25 | -4311.737 | 0.7 | air |  |
| 26 | 181.915 | 35.797 | SiO2 |  |
| 27 | 981.126 | 0.7 | air |  |
| 28 | 119.183 | 27.705 | SiO2 |  |
| 29 | 256.81 | 9.045 | air |  |
| 30 | 770.652 | 11 | SiO2 |  |
| 31 | 80 | 10.112 | air |  |
| 32 | 122.097 | 47 | SiO2 | asphere |
| 33 | 275.295 | 30.8535 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.114212E-07 | 1.060175E-11 | -7.279118E-16 | 4.276504E-20 | -7.962637E-25 |
| 3 | 0 | -7.330288E-08 | 1.877977E-11 | -1.654304E-15 | 1.154005E-19 | -3.6362E-24 |
| 7 | 0 | 1.794366E-08 | -1.74662E-12 | 2.819556E-16 | -1.250857E-20 | 4.866995E-25 |
| 11 | 0 | -1.072701E-07 | -1.342596E-12 | 7.030022E-16 | 5.449568E-20 | 5.143056E-23 |
| 17 | 0 | -1.232061E-08 | 1.881693E-12 | 2.948112E-17 | -2.584618E-21 | 1.22952E-26 |
| 23 | 0 | 5.143208E-09 | 1.895658E-13 | -2.954221E-18 | 5.204719E-23 | -5.427645E-28 |
| 32 | 0 | 2.598613E-08 | 5.14141E-12 | -1.743487E-16 | 4.963194E-20 | -1.94737E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure region, 27.3 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
