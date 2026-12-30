# Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-12
- source: US6995918B2
- example: Example 12, Table 12, FIG. 19, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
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

- Object at a distance of 63.346 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.65.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 973.794 | 19.006 | CaF2 |  |
| 2 | sphere | -274.73 | 408.564 | air |  |
| 3 | even asphere | -117.937 | 15 | CaF2 |  |
| 4 | sphere | -21944.448 | 22.129 | air |  |
| 5 | even asphere | -183.531 | -22.129 | mirror | concave mirror |
| 6 | sphere | -21944.448 | -15 | CaF2 |  |
| 7 | even asphere | -117.937 | -391.508 | air |  |
| 8 | even asphere | -2342.325 | -16.507 | CaF2 |  |
| 9 | sphere | 447.067 | -0.506 | air |  |
| 10 | even asphere | -376.377 | 0.506 | mirror | convex mirror |
| 11 | sphere | 447.067 | 16.507 | CaF2 |  |
| 12 | even asphere | -2342.325 | 373.416 | air |  |
| 13 | sphere | 1097.08 | 47.121 | CaF2 |  |
| 14 | even asphere | -515.51 | 27.362 | air |  |
| 15 | even asphere | 280.43 | 47.913 | CaF2 |  |
| 16 | sphere | 718.618 | 7.108 | air |  |
| 17 | even asphere | 198.349 | 27.611 | CaF2 |  |
| 18 | sphere | 249.428 | 300.922 | air |  |
| 19 | sphere | -216.473 | 10 | CaF2 |  |
| 20 | even asphere | 445.322 | 181.217 | air |  |
| 21 | even asphere | -171.59 | 10 | CaF2 |  |
| 22 | sphere | 666.307 | 32.257 | air |  |
| 23 | sphere | 625.617 | 30.422 | CaF2 |  |
| 24 | even asphere | -151.533 | 8.809 | air |  |
| 25 | sphere | infinity | 47.28 | air | stop |
| 26 | even asphere | 180.626 | 36.149 | CaF2 |  |
| 27 | sphere | -335.594 | 9.318 | air |  |
| 28 | sphere | 100.005 | 44.237 | CaF2 |  |
| 29 | even asphere | 88.936 | 17.909 | air |  |
| 30 | even asphere | 70.805 | 41.541 | CaF2 |  |
| 31 | sphere | -1049.267 | 30 | air |  |
| 32 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.255133E-08 | 1.395979E-13 | -1.009633E-16 | 4.472929E-21 | 1.933908E-24 | -3.573554E-28 |
| 3 | 0 | 1.715982E-08 | 1.867849E-13 | 1.91857E-17 | -5.826782E-20 | 9.440074E-24 | 1.973849E-28 |
| 5 | 0.8550872 | 1.081079E-08 | 1.551602E-13 | 7.022939E-18 | -6.098034E-21 | 4.929424E-25 | 1.438389E-29 |
| 7 | 0 | 1.715982E-08 | 1.867849E-13 | 1.91857E-17 | -5.826782E-20 | 9.440074E-24 | 1.973849E-28 |
| 8 | 0 | 3.098651E-09 | 2.787833E-13 | -1.677261E-16 | 1.684901E-20 | -7.086691E-25 | 6.530829E-30 |
| 10 | 0.9872928 | 1.142429E-09 | 4.039291E-13 | -8.905924E-17 | 4.728326E-21 | 2.776075E-25 | -3.188109E-29 |
| 12 | 0 | 3.098651E-09 | 2.787833E-13 | -1.677261E-16 | 1.684901E-20 | -7.086691E-25 | 6.530829E-30 |
| 14 | 0 | -8.058628E-09 | 5.469068E-13 | -1.863316E-17 | 4.646973E-22 | -6.797904E-27 | 4.401325E-32 |
| 15 | 0 | 8.819915E-10 | 1.397684E-13 | -9.400188E-19 | 0 | 1.176176E-27 | 0 |
| 17 | 0 | -1.822365E-08 | 3.451273E-13 | -2.486759E-17 | 4.418373E-22 | -5.160404E-27 | -1.986704E-31 |
| 20 | 0 | 3.055326E-08 | 4.87376E-12 | 2.383916E-16 | -6.806035E-21 | 7.977247E-24 | -8.335599E-28 |
| 21 | 0 | -1.728562E-07 | 1.235438E-11 | 8.006503E-16 | -6.090344E-20 | -4.00498E-24 | -5.89495E-28 |
| 24 | 0 | 3.819315E-08 | 6.635548E-12 | -2.544128E-16 | 3.425391E-20 | -2.492308E-24 | 4.150762E-29 |
| 26 | 0 | 5.160883E-09 | -9.68787E-13 | -5.829555E-16 | 5.807106E-20 | -3.45819E-24 | 9.835304E-29 |
| 29 | 0 | -8.273895E-09 | 2.604783E-11 | -4.590743E-15 | 2.375151E-18 | -7.369796E-22 | 6.477749E-26 |
| 30 | 0 | -1.430127E-07 | -8.553894E-12 | -7.23577E-15 | 4.163768E-18 | -2.463212E-21 | 2.053279E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Second patent: US7092168B2 prints the same table. The distance behind surface 24 is 8.809 there
  and 8.609 here, and the term F of surface 1 is positive there and negative here. With the first
  ones the path difference falls from 0.74 to less than 0.01 wavelength, so they are taken.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 8.19 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
