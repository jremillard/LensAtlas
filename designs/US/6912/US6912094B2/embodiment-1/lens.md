# Lithography lens of quartz glass for 248 nm, NA 0.82

- lens: US6912094B2/embodiment-1
- source: US6912094B2
- example: First embodiment, Table 1, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.82
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 22 lenses of fused silica and no
mirror. The beam is narrow at only one place and not at two, which makes the lens shorter and saves
glass. Four surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.4 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.281 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.205.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.5 | SiO2 |  |
| 2 | 211.275 | 41.253 | air | asphere |
| 3 | -112.355 | 15 | SiO2 |  |
| 4 | 1957.054 | 8.327 | air |  |
| 5 | -1339.441 | 37.9 | SiO2 |  |
| 6 | -226.291 | 1 | air |  |
| 7 | -2414.978 | 46.229 | SiO2 |  |
| 8 | -235.64 | 1 | air |  |
| 9 | 1026.407 | 48.054 | SiO2 |  |
| 10 | -395.138 | 1 | air |  |
| 11 | 353.73 | 49.482 | SiO2 |  |
| 12 | -1276.637 | 1 | air |  |
| 13 | 209.039 | 50.371 | SiO2 |  |
| 14 | 875 | 1 | air | asphere |
| 15 | 215.723 | 44.255 | SiO2 |  |
| 16 | 125.93 | 32.223 | air |  |
| 17 | infinity | 17 | SiO2 |  |
| 18 | 170.295 | 21.427 | air |  |
| 19 | -644.129 | 15 | SiO2 |  |
| 20 | 267.78 | 83.89 | air |  |
| 21 | -111.25 | 15 | SiO2 |  |
| 22 | 766.547 | 11.872 | air |  |
| 23 | -503.294 | 53.098 | SiO2 |  |
| 24 | 1355 | 18.035 | air | asphere |
| 25 | -1349.778 | 36.393 | SiO2 |  |
| 26 | -233.841 | 1 | air |  |
| 27 | infinity | 43.709 | SiO2 |  |
| 28 | -279.044 | 1 | air |  |
| 29 | 298.15 | 55.792 | SiO2 |  |
| 30 | -1235.697 | 12.3 | air |  |
| 31 | infinity | 16.855 | air | stop |
| 32 | -795.958 | 24 | SiO2 |  |
| 33 | 278.236 | 27.029 | air |  |
| 34 | 500.126 | 58.684 | SiO2 |  |
| 35 | -393.024 | 10.492 | air |  |
| 36 | 2955.5 | 32.879 | SiO2 |  |
| 37 | -626.544 | 1 | air |  |
| 38 | 201.11 | 49.96 | SiO2 |  |
| 39 | 730.074 | 1 | air |  |
| 40 | 162.066 | 45.261 | SiO2 |  |
| 41 | 280 | 5.759 | air | asphere |
| 42 | 159.106 | 53.928 | SiO2 |  |
| 43 | 492.581 | 6.294 | air |  |
| 44 | infinity | 53 | SiO2 |  |
| 45 | infinity | 10.468 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.99872E-08 | 1.88253E-12 | -6.92844E-17 | 6.86429E-21 | -1.21174E-24 | 7.08409E-29 |
| 14 | 0 | 1.00733E-08 | -9.57452E-14 | 2.76746E-19 | -2.57352E-23 | 7.72339E-28 | -4.21223E-32 |
| 24 | 0 | 4.32781E-08 | -7.29382E-13 | -1.89306E-17 | 1.26587E-21 | -1.84258E-26 | 0 |
| 41 | 0 | -1.11168E-08 | 1.6991E-13 | -1.71278E-18 | -2.32359E-22 | 5.3617E-28 | 7.75398E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.82 |  | 0.0082 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10.468 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.82 at the image is printed. The one at the object is this times
  the magnification.
- Field: the image circle has a radius of 13.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
