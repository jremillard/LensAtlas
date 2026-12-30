# Lithography lens with two mirrors on one axis for 157 nm, 6 times smaller, NA 0.6

- lens: US6995918B2/example-5
- source: US6995918B2
- example: Example 5, Table 5, FIG. 12, in text.md
- type: lithography, mirrors and lenses
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.16667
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

- Object at a distance of 281.857 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.1.
- Field: image heights up to 14.4.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -276.517 | -185.013 | mirror | concave mirror |
| 2 | even asphere | 698.217 | 199.972 | mirror | concave mirror |
| 3 | even asphere | 507.773 | 48.488 | CaF2 |  |
| 4 | sphere | -238.848 | 9.987 | air |  |
| 5 | sphere | 253.725 | 25.649 | CaF2 |  |
| 6 | even asphere | 544.261 | 258.577 | air |  |
| 7 | sphere | -100.183 | 10 | CaF2 |  |
| 8 | even asphere | -348.125 | 108.113 | air |  |
| 9 | sphere | -205.877 | 10 | CaF2 |  |
| 10 | even asphere | -302.653 | 9.696 | air |  |
| 11 | sphere | infinity | 11.356 | air | stop |
| 12 | sphere | 388.065 | 23.35 | CaF2 |  |
| 13 | even asphere | -153.114 | 45.67 | air |  |
| 14 | even asphere | 227.862 | 40.204 | CaF2 |  |
| 15 | sphere | -163.407 | 1.004 | air |  |
| 16 | even asphere | 82.65 | 12.336 | CaF2 |  |
| 17 | sphere | 80.232 | 7.123 | air |  |
| 18 | sphere | 118.96 | 10 | CaF2 |  |
| 19 | even asphere | 54.261 | 1.597 | air |  |
| 20 | even asphere | 56.346 | 44.698 | CaF2 |  |
| 21 | sphere | -655.354 | 30 | air |  |
| 22 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.497949 | 5.904355E-08 | 4.604214E-12 | -6.840591E-16 | -4.60541E-19 | 4.455246E-22 | -9.166535E-26 |
| 2 | 3.80252 | -2.958077E-08 | -4.331805E-13 | -3.956055E-17 | 1.351662E-20 | -3.311509E-24 | 2.709386E-28 |
| 3 | 0 | -1.396795E-08 | -2.011294E-13 | 9.452577E-19 | 3.436796E-22 | -1.26417E-26 | 1.297626E-31 |
| 6 | 0 | -5.231213E-09 | -3.200408E-13 | -7.768341E-18 | 3.291916E-22 | 2.676252E-27 | -1.441611E-31 |
| 8 | 0 | 2.94864E-08 | -6.137758E-12 | -5.828601E-16 | -1.299053E-19 | 1.266056E-23 | -2.85933E-27 |
| 10 | 0 | 1.391954E-07 | -1.481745E-11 | -9.656666E-16 | 2.464643E-20 | 6.808416E-24 | 2.160253E-27 |
| 13 | 0 | 9.988863E-08 | 1.676874E-11 | -3.517423E-16 | 1.878125E-19 | -1.24298E-23 | 4.020013E-28 |
| 14 | 0 | -1.684369E-09 | -1.027341E-11 | -6.80787E-16 | 4.062904E-19 | -4.999088E-23 | 2.234236E-27 |
| 16 | 0 | -1.178575E-07 | 4.129293E-12 | 4.790552E-15 | 8.697392E-19 | -4.361816E-22 | 6.665268E-26 |
| 19 | 0 | 1.390299E-08 | -3.249927E-10 | -4.393543E-14 | 1.252755E-16 | -7.292427E-20 | 1.490664E-23 |
| 20 | 0 | 2.089833E-07 | -3.16911E-10 | -5.080159E-14 | 1.188278E-16 | -6.999891E-20 | 1.483259E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.16667 |  | 0.000667 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 8.64 to 14.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.05 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
