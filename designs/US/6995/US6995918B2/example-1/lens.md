# Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-1
- source: US6995918B2
- example: Example 1, Table 1, FIG. 4, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 10 lenses of calcium fluoride stand on
one straight axis. The field is an arc beside the axis, so the light passes beside the first mirror,
and no beam splitter is needed. An image is made on the way and focused on the wafer by the last
group of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 83.739 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.15.
- Field: image heights up to 19.75.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 989.392 | 18 | CaF2 |  |
| 2 | even asphere | -3595.508 | 1.697 | air |  |
| 3 | sphere | 236 | 24.359 | CaF2 |  |
| 4 | even asphere | 2462.14 | 300.511 | air |  |
| 5 | even asphere | -114.548 | 18 | CaF2 |  |
| 6 | sphere | -946.909 | 7.879 | air |  |
| 7 | even asphere | -185.804 | -7.879 | mirror | concave mirror |
| 8 | sphere | -946.909 | -18 | CaF2 |  |
| 9 | even asphere | -114.548 | -286.511 | air |  |
| 10 | sphere | 1428.922 | 324.39 | mirror | concave mirror |
| 11 | sphere | 380 | 48.405 | CaF2 |  |
| 12 | even asphere | -345.892 | 434.726 | air |  |
| 13 | even asphere | 102.426 | 18 | CaF2 |  |
| 14 | sphere | 225.926 | 45.944 | air |  |
| 15 | sphere | infinity | 21.343 | air | stop |
| 16 | even asphere | 2291.779 | 28.288 | CaF2 |  |
| 17 | sphere | -232.971 | 1 | air |  |
| 18 | even asphere | 68.389 | 22.403 | CaF2 |  |
| 19 | sphere | 275.504 | 1 | air |  |
| 20 | even asphere | 139.927 | 19.297 | CaF2 |  |
| 21 | sphere | 275.224 | 5.771 | air |  |
| 22 | even asphere | -963.793 | 27.452 | CaF2 |  |
| 23 | sphere | -228.789 | 1 | air |  |
| 24 | even asphere | 106.934 | 18 | CaF2 |  |
| 25 | sphere | -742.488 | 11.186 | air |  |
| 26 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.268074E-08 | -6.656739E-12 | 1.084352E-16 | -1.466501E-20 | 2.506755E-24 | -9.840963E-29 |
| 4 | 0 | -5.945159E-08 | 9.367805E-12 | -3.675672E-16 | 1.878106E-20 | -1.827522E-24 | 7.013708E-29 |
| 5 | 0 | -1.045454E-08 | 9.094085E-13 | 4.644093E-17 | 6.202292E-19 | -1.9634E-22 | 2.716627E-26 |
| 7 | 0 | -1.020658E-08 | -2.127267E-13 | -2.970263E-17 | 1.066496E-19 | -2.877088E-23 | 3.146892E-27 |
| 9 | 0 | -1.045454E-08 | 9.094085E-13 | 4.644093E-17 | 6.202292E-19 | -1.9634E-22 | 2.716627E-26 |
| 12 | 0 | 1.276943E-08 | -3.269379E-14 | -1.148753E-18 | 1.87103E-22 | -9.175707E-27 | 1.62937E-31 |
| 13 | 0 | -1.17728E-07 | -9.735382E-12 | -5.058594E-16 | -7.79408E-20 | 1.160369E-23 | -1.219551E-27 |
| 16 | 0 | 7.415847E-08 | -1.533594E-11 | 2.908683E-15 | -1.312466E-19 | -2.557773E-22 | 5.424698E-26 |
| 18 | -0.2765242 | -4.548406E-09 | 8.093119E-12 | -1.772233E-15 | -2.169524E-18 | 3.623462E-22 | -1.873086E-25 |
| 20 | -3.45239 | -1.157411E-07 | -3.193404E-11 | -1.695026E-15 | 3.936837E-18 | 2.639407E-22 | -5.908244E-25 |
| 22 | 0 | 1.441342E-07 | 1.875541E-11 | 8.365199E-15 | -6.884476E-18 | 7.408468E-21 | -4.850248E-25 |
| 24 | -0.5937621 | -2.497358E-07 | -8.672718E-11 | -1.119851E-14 | -1.058646E-17 | 1.061653E-20 | -1.104395E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the table leaves out the distance to the image. The calculated one is filled in. The
  whole length is 1170.0 mm with it, and the text says about 1170 mm.
- Second patent: US7092168B2 prints the same table, and each of the two texts has a few misread
  digits. The term E of surface 5 is -1.9634e-022 there and -1.9534e-022 here. With the first one
  the path difference falls from 0.26 to 0.01 wavelength, so it is taken.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 11.25 to 19.75 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
