# Lithography lens with four mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-17
- source: US6995918B2
- example: Example 17, Table 17, FIG. 24, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Four mirrors and 9 lenses of calcium fluoride stand on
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

- Object at a distance of 64.302 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.65.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 145.868 | 15.654 | CaF2 |  |
| 2 | sphere | 277.033 | 421.902 | air |  |
| 3 | even asphere | -331.764 | 15 | CaF2 |  |
| 4 | sphere | 427.187 | 37.533 | air |  |
| 5 | even asphere | -243.163 | -37.533 | mirror | concave mirror |
| 6 | sphere | 427.187 | -15 | CaF2 |  |
| 7 | even asphere | -331.764 | -400.174 | air |  |
| 8 | even asphere | -1050.59 | 462.707 | mirror | convex mirror |
| 9 | even asphere | 1082.335 | 45.592 | CaF2 |  |
| 10 | sphere | -506.181 | 419.093 | air |  |
| 11 | even asphere | -556.173 | -340.231 | mirror | concave mirror |
| 12 | sphere | 890.632 | -49.792 | CaF2 |  |
| 13 | even asphere | 129.563 | -12.279 | air |  |
| 14 | even asphere | 503.066 | 12.279 | mirror | concave mirror |
| 15 | even asphere | 129.563 | 49.792 | CaF2 |  |
| 16 | sphere | 890.632 | 308.936 | air |  |
| 17 | sphere | infinity | 34.831 | air | stop |
| 18 | sphere | 212.603 | 15 | CaF2 |  |
| 19 | sphere | 358.696 | 0.1 | air |  |
| 20 | even asphere | 154.082 | 17.867 | CaF2 |  |
| 21 | sphere | 14558.55 | 0.107 | air |  |
| 22 | even asphere | 233.915 | 24.251 | CaF2 |  |
| 23 | sphere | -182.46 | 0.246 | air |  |
| 24 | sphere | 102.219 | 15 | CaF2 |  |
| 25 | even asphere | 70.401 | 6.731 | air |  |
| 26 | even asphere | 78.313 | 40.387 | CaF2 |  |
| 27 | sphere | -274.349 | 36 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.543384E-08 | 2.008795E-13 | -5.987597E-17 | -7.178408E-22 |
| 3 | 0 | -1.396774E-08 | -1.312696E-12 | -4.099589E-17 | -1.20413E-21 |
| 5 | 2.136452 | 7.442417E-09 | 1.30612E-13 | 2.191394E-18 | -3.414108E-23 |
| 7 | 0 | -1.396774E-08 | -1.312696E-12 | -4.099589E-17 | -1.20413E-21 |
| 8 | 0.3674765 | -5.080134E-09 | -2.169803E-13 | -7.383666E-18 | -2.178985E-22 |
| 9 | 0 | -3.096618E-09 | 6.122886E-15 | -3.32413E-20 | -2.496687E-26 |
| 11 | -0.6480972 | 7.109927E-10 | -3.912529E-15 | 3.01603E-21 | -2.00902E-27 |
| 13 | 0 | -1.535424E-08 | -4.271143E-13 | -5.423533E-17 | 2.156146E-21 |
| 14 | -0.2947254 | 1.369848E-09 | -1.353039E-13 | 1.572367E-17 | -1.209804E-21 |
| 15 | 0 | -1.535424E-08 | -4.271143E-13 | -5.423533E-17 | 2.156146E-21 |
| 20 | 0 | -1.254255E-07 | -3.68962E-12 | -1.110656E-15 | 1.994369E-19 |
| 22 | 0 | -1.374196E-07 | -1.437806E-11 | 3.602627E-15 | -3.618777E-19 |
| 25 | 0 | 8.431891E-08 | -2.787295E-11 | -9.578735E-15 | -5.255927E-18 |
| 26 | 0 | 7.697163E-08 | 1.013236E-11 | -6.851146E-15 | -4.256775E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 36 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 9.56 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
