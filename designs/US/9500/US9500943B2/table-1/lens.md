# Immersion lithography system with 2 mirrors, 4:1, NA 1.04, first example

- lens: US9500943B2/table-1
- source: US9500943B2
- example: First example, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 1.04
- wavelength_um: 0.193306
- reading: AI

## Description

A catadioptric projection system by Nikon for printing computer chips with light of 193 nm and a
liquid between lens and wafer, from the patent "Projection optical system, exposure apparatus, and
exposure method". 2 mirrors in the first part correct color and field curvature; the picture is a
field beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.306 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70.25543 from surface 1.
- Stop: surface 33.
- Aperture: numerical aperture 1.04. It is printed for the side of the image.
- Field: image heights up to 17.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 444.281 | 45.45677 | 1.5603261 |  |
| 2 | even asphere | -192.24078 | 1 | air |  |
| 3 | sphere | 471.20391 | 35.53423 | 1.5603261 |  |
| 4 | sphere | -254.24538 | 122.19951 | air |  |
| 5 | even asphere | -159.65514 | 13 | 1.5603261 |  |
| 6 | sphere | -562.86259 | 9.00564 | air |  |
| 7 | sphere | -206.23868 | -9.00564 | mirror |  |
| 8 | sphere | -562.86259 | -13 | 1.5603261 |  |
| 9 | even asphere | -159.65514 | -107.19951 | air |  |
| 10 | sphere | 3162.83419 | 144.20515 | mirror |  |
| 11 | sphere | -389.01215 | 43.15699 | 1.5603261 |  |
| 12 | sphere | -198.92113 | 1 | air |  |
| 13 | sphere | 3915.27567 | 42.01089 | 1.5603261 |  |
| 14 | sphere | -432.52137 | 1 | air |  |
| 15 | sphere | 203.16777 | 62.58039 | 1.5603261 |  |
| 16 | even asphere | 515.92133 | 18.52516 | air |  |
| 17 | even asphere | 356.67027 | 20 | 1.5603261 |  |
| 18 | sphere | 269.51733 | 285.26014 | air |  |
| 19 | sphere | 665.61079 | 35.16606 | 1.5603261 |  |
| 20 | sphere | 240.55938 | 32.43496 | air |  |
| 21 | even asphere | -307.83344 | 15 | 1.5603261 |  |
| 22 | sphere | 258.17867 | 58.24284 | air |  |
| 23 | sphere | -1143.34122 | 51.43638 | 1.5603261 |  |
| 24 | sphere | -236.25969 | 6.67292 | air |  |
| 25 | even asphere | 1067.55487 | 15 | 1.5603261 |  |
| 26 | sphere | 504.02619 | 18.88857 | air |  |
| 27 | sphere | 4056.97655 | 54.00381 | 1.5603261 |  |
| 28 | sphere | -283.0436 | 1 | air |  |
| 29 | sphere | 772.31002 | 28.96307 | 1.5603261 |  |
| 30 | sphere | -8599.87899 | 1 | air |  |
| 31 | sphere | 667.92225 | 52.94747 | 1.5603261 |  |
| 32 | sphere | 36408.68946 | 2.30202 | air |  |
| 33 | sphere | infinity | 42.27703 | air | aperture stop |
| 34 | sphere | -2053.34123 | 30 | 1.5603261 |  |
| 35 | sphere | -514.67146 | 1 | air |  |
| 36 | sphere | 1530.45141 | 39.99974 | 1.5603261 |  |
| 37 | sphere | -540.23726 | 1 | air |  |
| 38 | sphere | 370.56341 | 36.15464 | 1.5603261 |  |
| 39 | even asphere | 12719.40982 | 1 | air |  |
| 40 | sphere | 118.92655 | 41.83608 | 1.5603261 |  |
| 41 | sphere | 190.40194 | 1 | air |  |
| 42 | sphere | 151.52892 | 52.42553 | 1.5603261 |  |
| 43 | even asphere | 108.67474 | 1.12668 | air |  |
| 44 | sphere | 91.54078 | 35.50067 | 1.5603261 |  |
| 45 | sphere | infinity | 6 | 1.47 | immersion liquid |
| 46 | sphere | infinity |  |  | image |

Materials are given by index: 1.5603261 is fused silica, the last one the liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.63025E-09 | 2.90424E-13 | 5.43348E-17 | 1.65523E-21 | 8.78237E-26 | 6.5336E-30 |
| 5 | 0 | 7.6659E-09 | 6.0992E-13 | -6.5366E-17 | 2.44925E-20 | -3.14967E-24 | 2.21672E-28 |
| 9 | 0 | 7.6659E-09 | 6.0992E-13 | -6.5366E-17 | 2.44925E-20 | -3.14967E-24 | 2.21672E-28 |
| 16 | 0 | -3.79715E-08 | 2.19518E-12 | -9.40364E-17 | 3.33573E-21 | -7.42012E-26 | 1.05652E-30 |
| 17 | 0 | -6.69596E-08 | 1.67561E-12 | -6.18763E-17 | 2.65428E-21 | -4.09555E-26 | 3.25841E-31 |
| 21 | 0 | -8.68772E-08 | -1.30306E-12 | -2.65902E-17 | -6.5683E-21 | 3.6698E-25 | -5.05595E-29 |
| 25 | 0 | -1.54049E-08 | 7.71505E-14 | 1.7576E-18 | 1.71383E-23 | 5.04584E-29 | 2.08622E-32 |
| 39 | 0 | -3.91974E-11 | 5.90682E-14 | 2.85949E-18 | -1.01828E-22 | 2.26543E-27 | -1.90645E-32 |
| 43 | 0 | 8.33324E-08 | 1.42277E-11 | -1.13452E-15 | 1.18459E-18 | -2.83937E-22 | 5.01735E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 6 | mm | 0.002 | printed | Table 1 |
| magnification | lateral magnification |  | 0.25 |  | 0.0002 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at the full numerical aperture, points of the wafer 11.5 and 17 mm from the axis
  are sharp to 0.004 and 0.003 waves rms after focusing, and their heights follow within 0.02 µm.
- On the axis the mirrors stand in the way; the axis is used only to check the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.04 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.25), and the patent gives the
  numerical aperture where the picture is.
