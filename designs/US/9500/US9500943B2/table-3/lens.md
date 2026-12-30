# Immersion lithography system with 4 mirrors, 4:1, NA 1.2, third example

- lens: US9500943B2/table-3
- source: US9500943B2
- example: Third example, Tables 3 and 4, in text.md
- type: lithography, mirrors and lenses
- elements: 24
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 1.2
- wavelength_um: 0.193306
- reading: AI

## Description

A catadioptric projection system by Nikon for printing computer chips with light of 193 nm and a
liquid between lens and wafer, from the patent "Projection optical system, exposure apparatus, and
exposure method". 4 mirrors in the first part correct color and field curvature; the picture is a
field beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.306 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 31.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: image heights up to 18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8 | 1.5603261 |  |
| 2 | sphere | infinity | 33 | air |  |
| 3 | even asphere | -139.904166 | 25.0422 | 1.5603261 |  |
| 4 | sphere | -163.96521 | 1 | air |  |
| 5 | sphere | 355.31617 | 60.7391 | 1.5603261 |  |
| 6 | sphere | -261.84115 | 1 | air |  |
| 7 | sphere | 277.33354 | 29.0109 | 1.5603261 |  |
| 8 | even asphere | 1091.322 | 224.5285 | air |  |
| 9 | sphere | -176.61872 | 20 | 1.5603261 |  |
| 10 | sphere | -515.6071 | 10.4614 | air |  |
| 11 | even asphere | -288.265019 | -10.4614 | mirror |  |
| 12 | sphere | -515.6071 | -20 | 1.5603261 |  |
| 13 | sphere | -176.61872 | -204.5285 | air |  |
| 14 | even asphere | -1304.972 | 518.3706 | mirror |  |
| 15 | sphere | -517.39842 | -241.3807 | mirror |  |
| 16 | sphere | -652.07494 | 171.3807 | mirror |  |
| 17 | even asphere | 795.78552 | 20 | 1.5603261 |  |
| 18 | sphere | 171.59382 | 41.4743 | air |  |
| 19 | sphere | -245.94525 | 20 | 1.5603261 |  |
| 20 | even asphere | 196.992321 | 95.1415 | air |  |
| 21 | even asphere | -394.124394 | 28.3218 | 1.5603261 |  |
| 22 | sphere | -273.72261 | 1 | air |  |
| 23 | sphere | 578.31684 | 49.6079 | 1.5603261 |  |
| 24 | sphere | -908.9642 | 1 | air |  |
| 25 | even asphere | -3896.964 | 23.114 | 1.5603261 |  |
| 26 | sphere | -713.30127 | 1 | air |  |
| 27 | sphere | 1494.96847 | 33.6453 | 1.5603261 |  |
| 28 | sphere | -1392.26668 | 100.2723 | air |  |
| 29 | sphere | 1382.10341 | 24.7691 | 1.5603261 |  |
| 30 | sphere | -2944133.036 | 5.3079 | air |  |
| 31 | sphere | infinity | 6.0869 | air | aperture stop |
| 32 | sphere | 596.9008 | 37.1298 | 1.5603261 |  |
| 33 | sphere | 524859.29548 | 1 | air |  |
| 34 | sphere | 367.83725 | 41.0495 | 1.5603261 |  |
| 35 | sphere | 1341.09674 | 1 | air |  |
| 36 | sphere | 180.61255 | 61.4605 | 1.5603261 |  |
| 37 | sphere | 464.28786 | 1 | air |  |
| 38 | sphere | 125.76761 | 49.2685 | 1.5603261 |  |
| 39 | even asphere | 218.215304 | 1 | air |  |
| 40 | sphere | 89.27467 | 40.3615 | 1.5603261 |  |
| 41 | even asphere | 89.51694 | 1.1254 | air |  |
| 42 | sphere | 79.35451 | 37.7011 | 1.5603261 |  |
| 43 | sphere | infinity | 1 | 1.43664 | water |
| 44 | sphere | infinity |  |  | image |

Materials are given by index: 1.5603261 is fused silica, the last one the liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.70121E-08 | 4.46586E-13 | 1.04583E-17 | 6.67573E-21 | -5.81072E-25 | 5.12889E-29 |
| 8 | 0 | 2.33442E-08 | -7.41117E-13 | 5.06507E-17 | -4.32871E-21 | 1.5685E-25 | -1.3325E-30 |
| 11 | 0 | -1.67447E-09 | -6.49516E-14 | -5.9305E-19 | -8.10217E-23 | 3.21506E-27 | -6.92598E-32 |
| 14 | 0 | 3.06927E-10 | 4.69465E-14 | -6.39759E-19 | 2.459E-23 | -8.28832E-28 | 1.58122E-32 |
| 17 | 0 | 1.03544E-08 | -1.28243E-12 | -3.97225E-17 | -8.03173E-21 | 3.90718E-25 | 1.64002E-30 |
| 20 | 0 | 1.00543E-08 | -3.32807E-12 | -1.38706E-17 | 2.64276E-21 | 1.41136E-25 | -6.70516E-30 |
| 21 | 0 | -3.94919E-10 | 9.50312E-14 | -1.02153E-18 | -1.2266E-22 | 3.11154E-27 | -4.99394E-31 |
| 25 | 0 | -9.13443E-09 | -8.61174E-14 | 4.52406E-19 | -2.29061E-23 | 5.86934E-28 | -7.10478E-33 |
| 39 | 0 | 2.66745E-08 | -3.15468E-13 | 7.16318E-17 | 1.41053E-21 | -2.22512E-25 | 1.68093E-29 |
| 41 | 0 | 2.45701E-07 | 4.19793E-11 | 4.83523E-15 | 2.02242E-18 | -1.59072E-22 | 1.41579E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 1 | mm | 0.002 | printed | Table 3 |
| magnification | lateral magnification |  | 0.25 |  | 0.0002 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the curvature of mirror 14 is printed -0.00078630 and taken as -0.00076630;
  the term with r^8 of surface 8 is printed 5.08507e-17 and taken as 5.06507e-17. Without these
  corrections the light of the exposed field does not come together; each of them was found by
  setting the printed numbers free one after the other.
- Traced in space at the full numerical aperture, points of the wafer 14 and 18 mm from the axis are
  sharp to 0.005 and 0.014 waves rms after focusing, and their heights follow within 0.02 µm.
- On the axis the mirrors stand in the way; the axis is used only to check the table.
- Surfaces called ASP in the patent are printed with their curvature; the radii here are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.25), and the patent gives the
  numerical aperture where the picture is.
