# Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-9
- source: US6995918B2
- example: Example 9, Table 9, FIG. 16, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 12 lenses of calcium fluoride stand on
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

- Object at a distance of 51 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.12.
- Field: image heights up to 14.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -1815.127 | 22.814 | CaF2 |  |
| 2 | even asphere | -265.701 | 23.3 | air |  |
| 3 | sphere | 1292.112 | 34.549 | CaF2 |  |
| 4 | even asphere | -329.343 | 239.736 | air |  |
| 5 | even asphere | -126.569 | 15 | CaF2 |  |
| 6 | sphere | 1807.475 | 23.6 | air |  |
| 7 | even asphere | -187.707 | -23.6 | mirror | concave mirror |
| 8 | sphere | 1807.475 | -15 | CaF2 |  |
| 9 | even asphere | -126.569 | -239.736 | air |  |
| 10 | even asphere | -329.343 | -34.549 | CaF2 |  |
| 11 | sphere | 1292.112 | -3.3 | air |  |
| 12 | even asphere | -816.892 | 3.3 | mirror | convex mirror |
| 13 | sphere | 1292.112 | 34.549 | CaF2 |  |
| 14 | even asphere | -329.343 | 292.223 | air |  |
| 15 | sphere | 2351.512 | 15.834 | CaF2 |  |
| 16 | even asphere | -927.736 | 0.1 | air |  |
| 17 | even asphere | 304.902 | 27.947 | CaF2 |  |
| 18 | sphere | 1478.904 | 10 | air |  |
| 19 | sphere | 218.515 | 27.908 | CaF2 |  |
| 20 | sphere | 527.237 | 169.549 | air |  |
| 21 | sphere | 278.804 | 10 | CaF2 |  |
| 22 | even asphere | 96.885 | 178.224 | air |  |
| 23 | even asphere | -147.17 | 10 | CaF2 |  |
| 24 | sphere | 2898.421 | 31.011 | air |  |
| 25 | sphere | 415.702 | 30.726 | CaF2 |  |
| 26 | even asphere | -182.24 | 9.109 | air |  |
| 27 | sphere | infinity | 45.578 | air | stop |
| 28 | even asphere | 190.492 | 37.309 | CaF2 |  |
| 29 | sphere | -267.624 | 7.977 | air |  |
| 30 | sphere | 95.129 | 41.064 | CaF2 |  |
| 31 | even asphere | 116.21 | 15.986 | air |  |
| 32 | even asphere | 91.034 | 43.273 | CaF2 |  |
| 33 | sphere | -411.423 | 30.3 | air |  |
| 34 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 5.530494E-08 | 1.163655E-12 | -6.282393E-17 | -2.629751E-21 | 6.200738E-25 | -2.301378E-29 |
| 4 | 0 | -1.892175E-08 | 4.266967E-13 | 1.121436E-17 | -3.030043E-21 | 1.63918E-25 | -3.981772E-30 |
| 5 | 0 | 1.663615E-07 | 9.890835E-12 | -1.309392E-15 | 6.427099E-19 | -2.79676E-22 | 4.335286E-26 |
| 7 | 0.0009165216 | 2.675984E-08 | 1.316128E-12 | 2.694592E-17 | -3.337487E-20 | -4.892624E-24 | 1.49494E-27 |
| 9 | 0 | 1.663615E-07 | 9.890835E-12 | -1.309392E-15 | 6.427099E-19 | -2.79676E-22 | 4.335286E-26 |
| 10 | 0 | -1.892175E-08 | 4.266967E-13 | 1.121436E-17 | -3.030043E-21 | 1.63918E-25 | -3.981772E-30 |
| 12 | 5 | -9.389111E-09 | 1.539504E-13 | 9.799722E-18 | -2.247802E-21 | 1.259049E-25 | -3.392339E-30 |
| 14 | 0 | -1.892175E-08 | 4.266967E-13 | 1.121436E-17 | -3.030043E-21 | 1.63918E-25 | -3.981772E-30 |
| 16 | 0 | 1.255592E-08 | -3.238808E-13 | 5.818116E-17 | -7.054083E-21 | 4.425044E-25 | -1.068897E-29 |
| 17 | 0 | 4.718829E-09 | -5.145083E-13 | 7.657683E-17 | -9.189123E-21 | 5.661917E-25 | -1.358877E-29 |
| 22 | 0 | -1.928999E-07 | -1.154247E-11 | 4.702416E-17 | -5.121045E-20 | 6.968981E-24 | -1.633272E-27 |
| 23 | 0 | -3.03532E-07 | -1.933933E-11 | -2.138991E-15 | -4.900557E-19 | 6.415923E-23 | -3.092374E-26 |
| 26 | 0 | 2.223625E-08 | 5.913986E-12 | -1.487766E-16 | 4.859942E-20 | -3.316785E-24 | 1.932364E-28 |
| 28 | 0 | 1.714079E-08 | 1.881607E-12 | -6.712043E-16 | 5.005422E-20 | -2.32066E-24 | 6.485526E-29 |
| 31 | 0 | -1.372556E-08 | 7.658069E-11 | -5.82811E-15 | 1.273953E-18 | -4.331702E-23 | 6.899488E-27 |
| 32 | 0 | -5.643649E-07 | 1.451319E-11 | -6.462196E-16 | -8.490119E-19 | 2.192732E-22 | -3.846738E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30.3 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the term C of the surfaces 26 and 28 is printed with the exponent e-18. Only e-16
  works: 0.01 instead of more than 500 wavelengths.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 7.7 to 14 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
