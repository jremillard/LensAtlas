# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 3

- lens: US6867922B1/example-3
- source: US6867922B1
- example: Numerical Example 3, FIG. 7, in text.md
- type: lithography, lenses
- elements: 17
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
and 7 aspheric surfaces correct the rest, so 17 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 78.337 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11 | SiO2 |  |
| 2 | 291.96 | 13.576 | air | asphere |
| 3 | -2468.391 | 18.43 | SiO2 |  |
| 4 | -212.937 | 2.174 | air |  |
| 5 | 632.276 | 36.661 | SiO2 |  |
| 6 | -195.51 | 1.716 | air |  |
| 7 | 209.897 | 30.803 | SiO2 | asphere |
| 8 | infinity | 10.964 | air |  |
| 9 | 179.37 | 11.379 | SiO2 |  |
| 10 | 85.411 | 36.359 | air |  |
| 11 | infinity | 9.31 | SiO2 |  |
| 12 | 137.526 | 70.188 | air | asphere |
| 13 | -94.815 | 9.31 | SiO2 |  |
| 14 | 354.874 | 22.479 | air |  |
| 15 | -94.483 | 10.344 | SiO2 |  |
| 16 | -819.857 | 20.429 | air |  |
| 17 | -1867.588 | 33.299 | SiO2 |  |
| 18 | -217.001 | 1 | air |  |
| 19 | infinity | 40 | SiO2 |  |
| 20 | -234.059 | 1 | air | asphere |
| 21 | 477.242 | 37.938 | SiO2 |  |
| 22 | -515.192 | 207.111 | air |  |
| 23 | 298.27 | 48.2 | SiO2 | asphere |
| 24 | infinity | 11.574 | air |  |
| 25 | 275.687 | 36.978 | SiO2 | asphere |
| 26 | infinity | 10.799 | air |  |
| 27 | 203.097 | 32.137 | SiO2 |  |
| 28 | 533.727 | 2.293 | air |  |
| 29 | 186.253 | 28.417 | SiO2 |  |
| 30 | 1013.907 | 5.512 | air |  |
| 31 | 1325.581 | 18.749 | SiO2 |  |
| 32 | 107.474 | 22.379 | air |  |
| 33 | 180.126 | 18.257 | SiO2 | asphere |
| 34 | infinity | 50.898 | air |  |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.73623E-08 | 1.03822E-12 | -3.965564E-16 | -5.505777E-21 | 3.907528E-24 | -2.229541E-28 |
| 7 | 0 | 4.848022E-09 | 4.158133E-12 | 1.071518E-16 | -9.26675E-21 | 1.709364E-25 | -4.176635E-29 |
| 12 | 0 | -1.028517E-07 | 1.142371E-11 | 1.548505E-15 | 3.030974E-19 | -8.699782E-24 | 1.590852E-26 |
| 20 | 0 | 2.096099E-08 | 3.467669E-13 | 2.256954E-18 | -4.666722E-23 | -1.19079E-27 | 8.053527E-32 |
| 23 | 0 | -3.621224E-09 | -5.579396E-13 | 7.419379E-18 | -3.142413E-22 | 7.943315E-27 | -9.396981E-32 |
| 25 | 0 | -2.374654E-08 | 3.14142E-13 | -2.583907E-18 | 8.955907E-23 | -8.404456E-27 | 7.322317E-32 |
| 33 | 0 | 6.8128365E-08 | 5.847001E-12 | -1.362069E-17 | 8.105142E-20 | -1.014027E-23 | 8.198208E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 50.898 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is not printed. It is the printed length of 1000 mm from mask to wafer minus
  all other distances.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an exposure region of 27.3 mm diameter. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
