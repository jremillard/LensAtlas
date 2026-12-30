# Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-14
- source: US6995918B2
- example: Example 14, Table 14, FIG. 21, in text.md
- type: lithography, mirrors and lenses
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Four mirrors and 6 lenses of calcium fluoride stand on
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

- Object at a distance of 397.959 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.12.
- Field: image heights up to 13.65.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -447.799 | -347.959 | mirror | concave mirror |
| 2 | even asphere | 11489.229 | 811.432 | mirror | concave mirror |
| 3 | even asphere | -804.784 | -422.009 | mirror | concave mirror |
| 4 | sphere | -1121.103 | -15 | CaF2 |  |
| 5 | sphere | -431.869 | -5.561 | air |  |
| 6 | even asphere | -1235.236 | 5.561 | mirror | convex mirror |
| 7 | sphere | -431.869 | 15 | CaF2 |  |
| 8 | sphere | -1121.103 | 423.009 | air |  |
| 9 | sphere | infinity | 56.691 | air | stop |
| 10 | sphere | -128.913 | 19.56 | CaF2 |  |
| 11 | even asphere | -108.272 | 0.309 | air |  |
| 12 | even asphere | 124.318 | 28.713 | CaF2 |  |
| 13 | sphere | 694.622 | 0.1 | air |  |
| 14 | even asphere | 78.512 | 42.819 | CaF2 |  |
| 15 | sphere | 219.566 | 9.184 | air |  |
| 16 | sphere | -741.75 | 15 | CaF2 |  |
| 17 | even asphere | 92.545 | 14.848 | air |  |
| 18 | even asphere | 73.579 | 20.344 | CaF2 |  |
| 19 | sphere | -2120.514 | 30 | air |  |
| 20 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.651069 | 2.374926E-08 | 1.702835E-12 | 1.390779E-17 | 2.614732E-20 | -7.722632E-24 | 7.560718E-28 |
| 2 | -4 | -1.043013E-08 | -1.51762E-13 | 4.98619E-18 | -2.37168E-21 | 2.760856E-25 | -1.354385E-29 |
| 3 | -0.07638388 | -1.823532E-10 | -2.150504E-16 | -1.108786E-21 | 1.340316E-26 | -1.379314E-31 | 5.943291E-37 |
| 6 | -3.827967 | -8.674101E-09 | -1.051516E-13 | -5.752138E-18 | 6.145431E-22 | -5.871993E-26 | 2.213211E-30 |
| 11 | 0 | 4.892931E-08 | -5.416482E-13 | 5.381903E-16 | 1.678633E-20 | -6.073286E-24 | 6.405299E-28 |
| 12 | 0 | 7.048042E-08 | 2.284679E-12 | -9.626527E-16 | 3.338522E-19 | -4.157626E-23 | 2.508234E-27 |
| 14 | 0 | -3.92414E-08 | -8.58264E-12 | 1.843538E-15 | -3.326077E-19 | 2.612172E-24 | 2.192107E-27 |
| 17 | 0 | 8.970756E-07 | 3.40222E-11 | 3.720934E-14 | 1.39515E-17 | -5.673999E-21 | 3.032464E-24 |
| 18 | 0 | 7.110875E-07 | -5.771239E-11 | 5.210874E-14 | -9.240921E-18 | 6.249971E-21 | 9.050086E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 10.24 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
