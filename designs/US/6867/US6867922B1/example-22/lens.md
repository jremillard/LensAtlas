# Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 22

- lens: US6867922B1/example-22
- source: US6867922B1
- example: Numerical Example 22, FIG. 67, in text.md
- type: lithography, lenses
- elements: 16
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
and 7 aspheric surfaces correct the rest, so 16 lenses are enough. All lenses are of quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193 nm, the wavelength of the patent: SiO2 1.5602.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 98.214 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 35.283 | SiO2 |  |
| 2 | -202.253 | 1 | air |  |
| 3 | 196.472 | 21.687 | SiO2 | asphere |
| 4 | infinity | 1 | air |  |
| 5 | 163.84 | 20.913 | SiO2 |  |
| 6 | 108.642 | 18.007 | air |  |
| 7 | infinity | 11 | SiO2 |  |
| 8 | 142.097 | 21.663 | air | asphere |
| 9 | -196.412 | 11 | SiO2 |  |
| 10 | 211.337 | 68.733 | air |  |
| 11 | infinity | 26.757 | SiO2 |  |
| 12 | -223.854 | 1 | air | asphere |
| 13 | 693.208 | 33.377 | SiO2 |  |
| 14 | -259.524 | 1 | air |  |
| 15 | 349.6 | 29.343 | SiO2 |  |
| 16 | -488.748 | 59.416 | air |  |
| 17 | infinity | 11 | SiO2 |  |
| 18 | 177.628 | 22.57 | air | asphere |
| 19 | -171.815 | 11 | SiO2 |  |
| 20 | 148.088 | 96.964 | air |  |
| 21 | infinity | 31.152 | air | diaphragm |
| 22 | infinity | 25.233 | SiO2 |  |
| 23 | -283.913 | 8.408 | air | asphere |
| 24 | 274.841 | 38.513 | SiO2 |  |
| 25 | -1832.307 | 100.711 | air |  |
| 26 | 239.348 | 33.96 | SiO2 | asphere |
| 27 | infinity | 1.033 | air |  |
| 28 | 169.199 | 32.449 | SiO2 |  |
| 29 | 540.334 | 1 | air |  |
| 30 | 120.352 | 44.3 | SiO2 |  |
| 31 | 86.48 | 3.768 | air |  |
| 32 | 93.41 | 41.306 | SiO2 |  |
| 33 | 100.526 | 37.24 | air | asphere |

SiO2 is fused silica with the index 1.5602.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.65079E-08 | -9.230325E-13 | 5.957551E-17 | -2.805723E-20 | 4.592119E-24 | -2.738347E-28 |
| 8 | 0 | 1.769184E-07 | 1.795818E-12 | -3.786678E-16 | -3.120635E-19 | 7.179478E-23 | -7.666732E-27 |
| 12 | 0 | -1.662398E-09 | 1.085256E-13 | -3.042158E-18 | 7.7064E-22 | -3.545587E-26 | 3.177747E-30 |
| 18 | 0 | -1.731542E-08 | -4.620024E-12 | -2.904976E-16 | -2.146101E-20 | -1.843132E-25 | -3.62119E-28 |
| 23 | 0 | 9.56298E-09 | 1.835166E-13 | 4.699629E-18 | 1.232888E-22 | -1.671856E-27 | 1.331041E-31 |
| 26 | 0 | -5.523449E-09 | -4.344737E-13 | -4.397292E-18 | -1.896027E-22 | 1.392972E-27 | -2.305348E-31 |
| 33 | 0 | 2.159918E-07 | 1.616246E-11 | 8.393394E-16 | -2.980107E-18 | 7.162464E-22 | -2.67524E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 37.24 | mm | 0.02 | printed | last thickness of the table |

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
