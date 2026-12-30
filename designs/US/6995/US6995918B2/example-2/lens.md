# Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-2
- source: US6995918B2
- example: Example 2, Table 2, FIG. 5, in text.md
- type: lithography, mirrors and lenses
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 9 lenses of calcium fluoride stand on one
straight axis. The field is an arc beside the axis, so the light passes beside the first mirror, and
no beam splitter is needed. An image is made on the way and focused on the wafer by the last group
of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 75.685 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.15.
- Field: image heights up to 16.25.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 297.627 | 19.775 | CaF2 |  |
| 2 | sphere | -1115.696 | 328.484 | air |  |
| 3 | even asphere | -160.548 | 18 | CaF2 |  |
| 4 | sphere | 2147.16 | 22.18 | air |  |
| 5 | even asphere | -203.139 | -22.18 | mirror | concave mirror |
| 6 | sphere | 2147.16 | -18 | CaF2 |  |
| 7 | even asphere | -160.548 | -313.164 | air |  |
| 8 | sphere | infinity | 365.344 | mirror | flat mirror |
| 9 | sphere | 1040.329 | 38.055 | CaF2 |  |
| 10 | even asphere | -387.846 | 1 | air |  |
| 11 | even asphere | 190.26 | 45.524 | CaF2 |  |
| 12 | sphere | 634.071 | 120.149 | air |  |
| 13 | sphere | 249.471 | 18 | CaF2 |  |
| 14 | even asphere | 127.136 | 325.385 | air |  |
| 15 | sphere | infinity | 1 | air | stop |
| 16 | sphere | 234.78 | 33.014 | CaF2 |  |
| 17 | even asphere | -336.281 | 1 | air |  |
| 18 | sphere | 144.606 | 35 | CaF2 |  |
| 19 | sphere | 968.534 | 16.804 | air |  |
| 20 | even asphere | -793.316 | 35 | CaF2 |  |
| 21 | sphere | -100 | 1 | air |  |
| 22 | even asphere | 88.381 | 25 | CaF2 |  |
| 23 | sphere | infinity | 32.947 | air |  |
| 24 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.372961E-08 | 3.473252E-13 | -3.19572E-16 | 9.094243E-20 | -1.434764E-23 | 1.206555E-27 | -4.210407E-32 |
| 3 | 0 | 2.151239E-08 | 9.541648E-12 | 4.776084E-16 | 7.380865E-20 | -2.06359E-23 | 4.825958E-27 | -5.593776E-31 |
| 5 | 0 | 4.532898E-09 | 1.823606E-12 | 1.222571E-16 | 1.631434E-20 | -8.711867E-25 | 2.964757E-28 | 1.525109E-33 |
| 7 | 0 | 2.151239E-08 | 9.541648E-12 | 4.776084E-16 | 7.380865E-20 | -2.06359E-23 | 4.825958E-27 | -5.593776E-31 |
| 10 | 0 | 5.040814E-10 | 2.625973E-13 | -1.989714E-17 | 9.422664E-22 | -2.700833E-26 | 4.650686E-31 | -4.262218E-36 |
| 11 | 0 | -5.072499E-09 | 1.389868E-13 | -1.647184E-17 | 3.468047E-22 | 3.873194E-28 | -2.799981E-31 | 4.425078E-37 |
| 14 | 0 | 3.310157E-08 | 2.186614E-12 | 3.087404E-16 | -3.918557E-20 | 1.130858E-23 | -1.107497E-27 | 6.460332E-32 |
| 17 | 0 | 1.858529E-07 | 1.966297E-11 | 2.828536E-15 | 2.203369E-19 | 1.18889E-22 | -2.552801E-26 | 7.612208E-30 |
| 20 | 0 | -1.667572E-07 | -3.379925E-11 | 7.374563E-15 | -5.503285E-19 | 1.402677E-23 | 2.115981E-27 | -8.027962E-31 |
| 22 | 0 | -4.993819E-08 | 7.233187E-12 | -2.042203E-15 | 3.653495E-20 | -2.309114E-22 | -5.309629E-26 | 5.80427E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the table leaves out the distance to the image. The calculated one is filled in. The
  whole length is 1205.0 mm with it, and the text says about 1205 mm.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 0 to 16.25 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
