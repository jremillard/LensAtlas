# Immersion lithography system with 6 mirrors, 5:1, NA 1.2, seventh example

- lens: US9500943B2/table-11
- source: US9500943B2
- example: Seventh example, Tables 11 and 12, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 1.2
- wavelength_um: 0.193306
- reading: AI

## Description

A catadioptric projection system by Nikon for printing computer chips with light of 193 nm and a
liquid between lens and wafer, from the patent "Projection optical system, exposure apparatus, and
exposure method". 6 mirrors in the first part correct color and field curvature; the picture is a
field beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.306 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.0159 from surface 1.
- Stop: surface 37.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: image heights up to 17.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8 | 1.5603261 |  |
| 2 | sphere | infinity | 11.6805 | air |  |
| 3 | even asphere | -2234.138 | 30.7011 | 1.5603261 |  |
| 4 | sphere | -244.82575 | 1 | air |  |
| 5 | sphere | 520.72375 | 50.6283 | 1.5603261 |  |
| 6 | sphere | -283.00136 | 1 | air |  |
| 7 | sphere | 455.76731 | 37.0794 | 1.5603261 |  |
| 8 | sphere | -509.2384 | 143.7025 | air |  |
| 9 | even asphere | -517.920033 | -123.7025 | mirror |  |
| 10 | even asphere | 15748.031 | 394.298 | mirror |  |
| 11 | sphere | -398.57468 | -201.7192 | mirror |  |
| 12 | sphere | -485.11237 | 157.8027 | mirror |  |
| 13 | even asphere | -1026.483 | -206.6789 | mirror |  |
| 14 | sphere | 329.37813 | 221.6789 | mirror |  |
| 15 | sphere | 411.95851 | 28.1592 | 1.5603261 |  |
| 16 | sphere | -3890.38387 | 1.1778 | air |  |
| 17 | sphere | 141.65647 | 33.487 | 1.5603261 |  |
| 18 | even asphere | 219.9978 | 1 | air |  |
| 19 | sphere | 216.0957 | 28.6534 | 1.5603261 |  |
| 20 | sphere | 461.77835 | 1 | air |  |
| 21 | sphere | 202.12479 | 20.2182 | 1.5603261 |  |
| 22 | sphere | 117.79321 | 2.6054 | air |  |
| 23 | even asphere | 128 | 20 | 1.5603261 |  |
| 24 | sphere | 98.31887 | 51.9992 | air |  |
| 25 | sphere | -251.39135 | 35.2622 | 1.5603261 |  |
| 26 | even asphere | 157.185746 | 89.1855 | air |  |
| 27 | even asphere | 6596.306 | 42.0591 | 1.5603261 |  |
| 28 | sphere | -303.33648 | 2.1164 | air |  |
| 29 | sphere | 606.18864 | 28.5148 | 1.5603261 |  |
| 30 | sphere | 488.85229 | 11.9006 | air |  |
| 31 | sphere | 811.0926 | 45.2273 | 1.5603261 |  |
| 32 | sphere | -813.38538 | 1 | air |  |
| 33 | sphere | 1012.41934 | 42.1336 | 1.5603261 |  |
| 34 | sphere | -973.6483 | 21.5611 | air |  |
| 35 | sphere | -32382.9741 | 29.5159 | 1.5603261 |  |
| 36 | sphere | -1075.05682 | 1 | air |  |
| 37 | sphere | infinity | 6.3302 | air | aperture stop |
| 38 | sphere | 371.59007 | 56.0505 | 1.5603261 |  |
| 39 | sphere | -4689.87645 | 9.3746 | air |  |
| 40 | sphere | 204.82419 | 53.7618 | 1.5603261 |  |
| 41 | sphere | 494.59116 | 1 | air |  |
| 42 | sphere | 125.95227 | 57.4813 | 1.5603261 |  |
| 43 | even asphere | 267.029827 | 1.0101 | air |  |
| 44 | sphere | 92.58526 | 43.4772 | 1.5603261 |  |
| 45 | even asphere | 106.990777 | 1.036 | air |  |
| 46 | sphere | 85.28679 | 42.2466 | 1.5603261 |  |
| 47 | sphere | infinity | 1 | 1.43664 | water |
| 48 | sphere | infinity |  |  | image |

Materials are given by index: 1.5603261 is fused silica, the last one the liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.286E-08 | 2.01003E-12 | -1.86171E-16 | 4.72866E-21 | 4.25382E-26 | -8.36739E-30 |
| 9 | 0 | 5.30847E-09 | 2.32487E-13 | -9.96057E-18 | 1.35214E-21 | -9.28498E-26 | 2.73795E-30 |
| 10 | 0 | -1.46917E-08 | 2.39879E-13 | 1.88016E-18 | -1.0867E-22 | 1.55922E-27 | -1.05341E-32 |
| 13 | 0 | 2.25661E-09 | 8.15504E-13 | -1.75777E-16 | 1.6472E-20 | -2.44697E-24 | 2.57932E-28 |
| 18 | 0 | 7.76937E-08 | -8.42991E-12 | 3.25677E-16 | 8.77802E-23 | -2.71916E-25 | -2.2523E-30 |
| 23 | 0 | 1.83201E-07 | -2.17156E-11 | 1.87637E-15 | -2.53394E-19 | 1.70711E-23 | -1.55669E-27 |
| 26 | 0 | 3.50299E-09 | -5.60629E-12 | -2.85922E-18 | 2.57458E-20 | -2.26908E-24 | 3.14291E-29 |
| 27 | 0 | -1.73728E-08 | 2.07225E-13 | -7.8804E-18 | 2.9986E-22 | -9.28797E-27 | 3.18623E-31 |
| 43 | 0 | 4.54024E-08 | -8.98172E-13 | 6.42893E-17 | 5.94025E-22 | -6.11068E-26 | 4.37709E-30 |
| 45 | 0 | 2.17665E-07 | 2.75156E-11 | 1.89892E-15 | 3.4596E-19 | 7.2396E-23 | -1.19099E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 1 | mm | 0.004 | printed | Table 11 |
| magnification | lateral magnification |  | -0.2 |  | 0.00032 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the term with r^10 of surface 13 is printed 1.0472e-20 and taken as
  1.6472e-20; the term with r^8 of surface 27 is printed -7.6804e-18 and taken as -7.8804e-18.
  Without these corrections the light of the exposed field does not come together; each of them was
  found by setting the printed numbers free one after the other.
- Traced in space at the full numerical aperture, points of the wafer 13 and 17 mm from the axis are
  sharp to 0.010 and 0.014 waves rms after focusing, and their heights follow within 0.11 µm.
- On the axis the mirrors stand in the way; the axis is used only to check the table.
- Surfaces called ASP in the patent are printed with their curvature; the radii here are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.2), and the patent gives the
  numerical aperture where the picture is.
