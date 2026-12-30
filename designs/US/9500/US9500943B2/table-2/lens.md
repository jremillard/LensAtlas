# Immersion lithography system with 2 mirrors, 4:1, NA 1.04, second example

- lens: US9500943B2/table-2
- source: US9500943B2
- example: Second example, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 25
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

- Object at a distance of 72.14497 from surface 1.
- Stop: surface 33.
- Aperture: numerical aperture 1.04. It is printed for the side of the image.
- Field: image heights up to 17.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 295.66131 | 46.03088 | 1.5603261 |  |
| 2 | even asphere | -228.07826 | 1.02581 | air |  |
| 3 | sphere | 847.63618 | 40.34103 | 1.5603261 |  |
| 4 | sphere | -207.90948 | 124.65407 | air |  |
| 5 | even asphere | -154.57886 | 13 | 1.5014548 |  |
| 6 | sphere | -667.19164 | 9.5858 | air |  |
| 7 | sphere | -209.52775 | -9.5858 | mirror |  |
| 8 | sphere | -667.19164 | -13 | 1.5014548 |  |
| 9 | even asphere | -154.57886 | -109.65407 | air |  |
| 10 | sphere | 2517.52751 | 147.23986 | mirror |  |
| 11 | sphere | -357.71318 | 41.75496 | 1.5603261 |  |
| 12 | sphere | -196.81705 | 1 | air |  |
| 13 | sphere | 8379.53651 | 40 | 1.5603261 |  |
| 14 | sphere | -454.8102 | 8.23083 | air |  |
| 15 | sphere | 206.30063 | 58.07852 | 1.5603261 |  |
| 16 | even asphere | 367.14898 | 24.95516 | air |  |
| 17 | even asphere | 258.66863 | 20 | 1.5603261 |  |
| 18 | sphere | 272.27694 | 274.16477 | air |  |
| 19 | sphere | 671.4237 | 49.62123 | 1.5603261 |  |
| 20 | sphere | 225.79907 | 35.51978 | air |  |
| 21 | even asphere | -283.63484 | 15.10751 | 1.5603261 |  |
| 22 | sphere | 261.37852 | 56.71822 | air |  |
| 23 | sphere | -1947.68869 | 54.63076 | 1.5603261 |  |
| 24 | sphere | -227.05849 | 5.77639 | air |  |
| 25 | even asphere | 788.97953 | 15.54026 | 1.5603261 |  |
| 26 | sphere | 460.12935 | 18.83954 | air |  |
| 27 | sphere | 1925.75038 | 56.54051 | 1.5603261 |  |
| 28 | sphere | -295.06884 | 1 | air |  |
| 29 | sphere | 861.21046 | 52.50515 | 1.5603261 |  |
| 30 | sphere | -34592.86759 | 1 | air |  |
| 31 | sphere | 614.86639 | 37.34179 | 1.5603261 |  |
| 32 | sphere | 39181.66426 | 1 | air |  |
| 33 | sphere | infinity | 46.2752 | air | aperture stop |
| 34 | sphere | -11881.91854 | 30 | 1.5603261 |  |
| 35 | sphere | -631.95129 | 1 | air |  |
| 36 | sphere | 1465.88641 | 39.89113 | 1.5603261 |  |
| 37 | sphere | -542.10144 | 1 | air |  |
| 38 | sphere | 336.45791 | 34.80369 | 1.5603261 |  |
| 39 | even asphere | 2692.15238 | 1 | air |  |
| 40 | sphere | 112.42843 | 43.53915 | 1.5603261 |  |
| 41 | sphere | 189.75478 | 1 | air |  |
| 42 | sphere | 149.91358 | 42.41577 | 1.5014548 |  |
| 43 | even asphere | 107.28888 | 1.06533 | air |  |
| 44 | sphere | 90.28791 | 31.06087 | 1.5014548 |  |
| 45 | sphere | infinity | 1 | 1.47 |  |
| 46 | sphere | infinity | 3 | 1.5603261 |  |
| 47 | sphere | infinity | 5 | 1.47 | immersion liquid |
| 48 | sphere | infinity |  |  | image |

Materials are given by index: 1.5603261 is fused silica, 1.5014548 calcium fluoride, the last one
the liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 9.57585E-09 | 7.0969E-13 | 1.30845E-16 | -5.52152E-22 | 4.46914E-25 | -2.07483E-29 |
| 5 | 0 | 1.16631E-08 | 6.70616E-13 | -1.87976E-17 | 1.71587E-20 | -2.34827E-24 | 1.90285E-28 |
| 9 | 0 | 1.16631E-08 | 6.70616E-13 | -1.87976E-17 | 1.71587E-20 | -2.34827E-24 | 1.90285E-28 |
| 16 | 0 | -4.06017E-08 | 2.22513E-12 | -9.05E-17 | 3.29839E-21 | -7.46596E-26 | 1.06948E-30 |
| 17 | 0 | -6.69592E-08 | 1.42455E-12 | -5.65516E-17 | 2.48078E-21 | -2.91653E-26 | 1.53981E-31 |
| 21 | 0 | -7.97186E-08 | -1.32969E-12 | -1.98377E-17 | -4.95016E-21 | 2.53886E-25 | -4.16817E-29 |
| 25 | 0 | -1.55844E-08 | 7.27672E-14 | 1.906E-18 | 1.21465E-23 | -7.56829E-29 | 1.86889E-32 |
| 39 | 0 | -6.91993E-11 | 7.80595E-14 | 3.31216E-18 | -1.39159E-22 | 3.69991E-27 | -4.01347E-32 |
| 43 | 0 | 8.30019E-08 | 1.24781E-11 | -9.26768E-16 | 1.08933E-18 | -3.01514E-22 | 5.41882E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 5 | mm | 0.002 | printed | Table 2 |
| magnification | lateral magnification |  | 0.25 |  | 0.0002 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at the full numerical aperture, points of the wafer 11.5 and 17 mm from the axis
  are sharp to 0.003 and 0.006 waves rms after focusing, and their heights follow within 0.02 µm.
- On the axis the mirrors stand in the way; the axis is used only to check the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.04 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.25), and the patent gives the
  numerical aperture where the picture is.
