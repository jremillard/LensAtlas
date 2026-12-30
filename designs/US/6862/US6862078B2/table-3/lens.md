# Lithography lens for 193 nm, NA 0.8, four aspheric surfaces

- lens: US6862078B2/table-3
- source: US6862078B2
- example: Second embodiment, Tables 3 and 4, FIG. 3, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.8
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. 25 lenses of quartz glass and calcium
fluoride and four aspheric surfaces. The calcium fluoride keeps the colors together, so the laser
line need not be so narrow.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.5603261 and CaF2 1.5014548.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 68.91 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.52 | SiO2 |  |
| 2 | 396.77 | 3 | air | asphere |
| 3 | 254.008 | 24.42 | CaF2 |  |
| 4 | -934.473 | 3 | air |  |
| 5 | -12906.162 | 12 | SiO2 |  |
| 6 | 155.27 | 48.71 | air | asphere |
| 7 | -138.969 | 19.68 | SiO2 |  |
| 8 | -365.69 | 12.17 | air |  |
| 9 | -721.284 | 42.56 | CaF2 |  |
| 10 | -372.35 | 14.41 | air |  |
| 11 | 8373.957 | 52.39 | CaF2 |  |
| 12 | -354.413 | 8.35 | air |  |
| 13 | 1031.713 | 49.83 | SiO2 |  |
| 14 | -549.575 | 21.26 | air |  |
| 15 | 249.361 | 64.78 | CaF2 |  |
| 16 | 1823.143 | 3 | air |  |
| 17 | 291.668 | 38.62 | CaF2 |  |
| 18 | 811.496 | 3.72 | air |  |
| 19 | 211.542 | 26.55 | CaF2 |  |
| 20 | 282.982 | 3.52 | air |  |
| 21 | 150.387 | 23.88 | SiO2 |  |
| 22 | 168.182 | 36.14 | air |  |
| 23 | -3641.124 | 12 | SiO2 |  |
| 24 | 125.009 | 38.28 | air |  |
| 25 | -156.902 | 14.19 | SiO2 |  |
| 26 | 123.218 | 43.61 | air | asphere |
| 27 | -116.259 | 12.95 | SiO2 |  |
| 28 | 1233.016 | 10.6 | air |  |
| 29 | -813.248 | 37.67 | CaF2 |  |
| 30 | -193.265 | 3 | air |  |
| 31 | -368.334 | 26.36 | SiO2 |  |
| 32 | -224.645 | 3.01 | air |  |
| 33 | 1410.985 | 63.02 | SiO2 |  |
| 34 | -218.896 | 4.24 | air |  |
| 35 | infinity | 4.18 | air | diaphragm |
| 36 | 326.13 | 46.86 | CaF2 |  |
| 37 | -1078.234 | 17.43 | air |  |
| 38 | -378.423 | 57.18 | SiO2 |  |
| 39 | 1092.919 | 84.29 | air |  |
| 40 | 265.072 | 64.79 | CaF2 |  |
| 41 | -1076.165 | 3.15 | air |  |
| 42 | 175.673 | 39.4 | SiO2 |  |
| 43 | 389.87 | 3.07 | air |  |
| 44 | 132.696 | 44 | SiO2 |  |
| 45 | 558.221 | 12.33 | air |  |
| 46 | -1378.349 | 12.26 | SiO2 |  |
| 47 | 409.951 | 6.01 | air | asphere |
| 48 | 96.901 | 24.21 | CaF2 |  |
| 49 | 164.26 | 11.54 | air |  |
| 50 | 333.758 | 18.07 | CaF2 |  |
| 51 | 2155.618 | 12.21 | air |  |

SiO2 is fused silica with the index 1.5603261; CaF2 is calcium fluoride with the index 1.5014548.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.77826E-08 | 1.834493E-12 | -8.61369E-17 | -3.10456E-21 |
| 6 | 0 | -1.19582E-07 | 5.72777E-13 | 2.53461E-17 | -1.74207E-21 |
| 26 | 0 | 1.01023E-07 | -1.16323E-11 | -5.88509E-16 | 2.98472E-20 |
| 47 | 0 | 4.35107E-08 | -2.37192E-12 | -2.46845E-16 | 1.56567E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12.21 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it lies in the third lens group. The plane without glass there is taken.
- The magnification is not printed. The table gives 0.25.
- The printed length of 1323.33 mm from mask to wafer follows from the table.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- For surface 6 the constant D is printed as "-174207E-20", without its decimal point. It is read as
  -0.174207E-20, like all other constants of the table. This halves the blur at the edge of the field.
- At the edge of the field the light still meets only within 2.5 micrometers (rms radius), much more than a
  lens for making chips allows. So one more small misprint is likely; it was not found. A10 of surface
  47 is the first to look at: with 1.58E-20 for 1.56567E-20 the blur is less than half.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
- A10 of surface 6: the text prints -174207E-20, without a decimal point. -0.174207E-20 is taken,
  like the numbers beside it. The blur at the edge of the field falls from 4.4 to 2.7 um with it.
