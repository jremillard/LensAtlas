# Six freeform mirrors for EUV lithography, NA 0.5

- lens: US8810903B2/example-1
- source: US8810903B2
- example: First embodiment (FIG. 2)
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirror
- configurations: 1
- object: finite
- magnification: 0.125
- numerical_aperture: 0.5
- object_field_mm: 104 x 8
- wavelength_um: 0.0135
- reading: AI

## Description

A projection system by Carl Zeiss SMT that prints a mask onto a wafer with extreme ultraviolet
light, eight times smaller. No glass is transparent at 13.5 nm, so it consists of six mirrors. None
of them is symmetric about an axis: each surface is a conic plus a polynomial in x and y, and each
is shifted and tilted. The light zigzags between the mirrors and passes through a hole in the last
mirror and then through a hole in the fifth. The system is 1.5 m long.

![FIG. 2](../figures/fig-2.png)

## Conventions

- Lengths in mm. z points from the object plane to the image plane, y is up in the plane of
  symmetry, and x is across.
- "Thickness" is the change in z to the next surface. It is negative where light runs back.
- Each mirror: Z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C X^m Y^n, with r² = X² + Y² and
  c = 1/radius. `X2Y` is the coefficient of X² Y.
- Each mirror's vertex is moved by "Y decenter" from the common z axis and then turned about its
  own x axis by "X rotation". A positive rotation turns the +z axis towards +y. Every mirror is
  placed from the common axis, not from the mirror before it.

## System

- Object plane at z = 0. Magnification 1/8, image-side NA 0.5, so the object-side NA is 0.0625.
- Object field: 104 x 8 mm (image field 13 x 1 mm), centered at x = 0, y = 104. The patent does
  not print the 104. It is the point from which the printed ray angles are met.
- Stop: on mirror 3, a circle about its vertex. Its size is not printed. Use the round cone with half
  angle asin(0.0625) about the ray through the vertex of mirror 3.
- The holes and the shadow they cast are ignored.
- Wavelength 13.5 nm.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| object | infinity | 425.42 | air |  |
| 1 | 294.947 | -325.42 | mirror | M1 |
| 2 | 681.039 | 690.757 | mirror | M2 |
| 3 | 319.431 | -244.337 | mirror | M3, stop |
| 4 | 396.876 | 913.58 | mirror | M4 |
| 5 | 1749.322 | -620.71 | mirror | M5 |
| 6 | 834.214 | 660.71 | mirror | M6 |
| image | infinity | 0 | air | z = 1500.000 |

| term | M1 | M2 | M3 | M4 | M5 | M6 |
|---|---|---|---|---|---|---|
| K | -8.972907E-01 | -2.722153E-01 | 6.009025E+00 | -2.083103E-01 | 3.438760E+01 | 3.027724E-01 |
| X2 | -6.723739E-04 | -9.397624E-05 | -5.616960E-04 | -1.596929E-04 | 9.008585E-06 | 3.436254E-05 |
| Y2 | -7.259542E-04 | -1.245430E-04 | -4.962660E-04 | -1.209634E-04 | 2.711820E-06 | 3.328586E-05 |
| X2Y1 | -2.611787E-07 | 9.438147E-09 | -6.471824E-07 | -1.397345E-07 | -3.166886E-08 | 4.403654E-10 |
| Y3 | 1.848873E-07 | 2.540415E-08 | 4.939085E-07 | -1.842875E-07 | 5.311486E-09 | 6.726500E-10 |
| X4 | -5.585253E-10 | -3.707750E-11 | -2.414232E-08 | -1.057114E-10 | 9.436063E-10 | 1.898115E-12 |
| X2Y2 | -1.454988E-09 | -1.447610E-10 | -4.434814E-08 | -5.420267E-11 | 1.946694E-09 | 4.974829E-12 |
| Y4 | -5.523329E-09 | -2.392090E-11 | -1.815299E-08 | 4.380159E-10 | 9.997897E-10 | 3.488151E-12 |
| X4Y1 | -1.364069E-12 | 1.084325E-15 | -3.114225E-11 | -1.197000E-12 | 5.182403E-14 | 4.428526E-16 |
| X2Y3 | 6.732062E-12 | 1.382697E-13 | 9.802932E-11 | -1.950774E-12 | 4.779360E-13 | 1.769320E-16 |
| Y5 | 3.635430E-11 | 0.000000E+00 | 7.767198E-11 | -1.559300E-12 | 3.401358E-13 | 4.373202E-16 |
| X6 | -2.750390E-15 | -9.087823E-17 | -9.415776E-13 | -4.463189E-16 | 1.620585E-15 | 9.932173E-19 |
| X4Y2 | 2.324635E-14 | -5.352295E-17 | -3.094331E-12 | 7.684993E-15 | 5.526453E-15 | 3.332327E-18 |
| X2Y4 | 3.956161E-15 | -2.030722E-16 | -3.217471E-12 | 3.107748E-15 | 5.847027E-15 | 3.759258E-18 |
| Y6 | -1.092384E-13 | -8.567898E-17 | -7.281446E-13 | -7.204126E-16 | 1.552120E-15 | 1.038153E-18 |
| X6Y1 | -1.179589E-16 | 4.377060E-19 | -1.789065E-16 | -1.451963E-19 | 3.245847E-19 | 1.324484E-22 |
| X4Y3 | -2.570887E-16 | 0.000000E+00 | 1.023466E-14 | -4.269245E-17 | 1.564405E-18 | -9.051915E-22 |
| X2Y5 | -8.917936E-17 | 7.695621E-21 | 1.492914E-14 | -1.217398E-17 | 2.326082E-18 | -1.811267E-22 |
| Y7 | 1.236168E-16 | 0.000000E+00 | 4.771084E-15 | 5.163018E-18 | 7.533041E-19 | 2.904675E-22 |
| X8 | 7.305784E-20 | -2.087892E-22 | -4.992347E-17 | -9.852110E-22 | 5.510114E-21 | -9.878544E-26 |
| X6Y2 | 6.107242E-19 | -8.775175E-22 | -2.298856E-16 | -2.713369E-20 | 2.453885E-20 | 6.254655E-25 |
| X4Y4 | 5.443174E-19 | -2.629666E-22 | -3.296922E-16 | 3.809184E-20 | 3.817638E-20 | 4.270350E-24 |
| X2Y6 | -6.091249E-19 | -8.692919E-23 | -1.689920E-16 | 3.730606E-21 | 2.483560E-20 | 4.657493E-24 |
| Y8 | -2.536724E-19 | 8.059798E-24 | -2.318537E-17 | -7.839829E-21 | 6.692413E-21 | 1.504196E-24 |
| Y decenter (mm) | 68.139 | -264.855 | 176.907 | -28.983 | 101.914 | 97.59 |
| X rotation (deg) | -1.258 | 25.0 | 1.304 | 25.0 | 0.098 | 0.498 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | magnification, magnitude | object y 103 to 105 | 0.125 |  | 0.0005 | printed | "reducing magnification level is 8x" |
| shift | distance of the image from the object axis, along y | x 0, y 104 | 0.42 | mm | 0.01 | printed | object-image shift |
| angle0 | angle of the principal ray at the object | x 0, y 104 | 5.9 | deg | 0.05 | printed | text |
| inc1 | incidence of the principal ray on M1 | x 0, y 104 | 16.01 | deg | 0.01 | printed | text |
| inc2 | incidence of the principal ray on M2 | x 0, y 104 | 7.14 | deg | 0.01 | printed | text |
| inc3 | incidence of the principal ray on M3 | x 0, y 104 | 13.13 | deg | 0.01 | printed | text |
| inc4 | incidence of the principal ray on M4 | x 0, y 104 | 7.21 | deg | 0.01 | printed | text |
| inc5 | incidence of the principal ray on M5 | x 0, y 104 | 0.00 | deg | 0.01 | printed | text |
| inc6 | incidence of the principal ray on M6 | x 0, y 104 | 0.00 | deg | 0.01 | printed | text |
| max1 | largest incidence on M1 | x 0, y 104, whole pupil | 22.55 | deg | 0.1 | printed | text |
| max2 | largest incidence on M2 | x 0, y 104, whole pupil | 9.62 | deg | 0.1 | printed | text |
| max3 | largest incidence on M3 | x 0, y 104, whole pupil | 13.90 | deg | 0.1 | printed | text |
| max4 | largest incidence on M4 | x 0, y 104, whole pupil | 10.16 | deg | 0.1 | printed | text |
| max5 | largest incidence on M5 | x 0, y 104, whole pupil | 16.23 | deg | 0.1 | printed | text |
| max6 | largest incidence on M6 | x 0, y 104, whole pupil | 4.37 | deg | 0.1 | printed | text |
| rms | rms wavefront error, tilt and focus removed | x 0, y 104 | 0.02 | waves | 0.005 | printed | text |

## Printed but not compared

- Distortion 12 nm and field curvature 9 nm: the patent does not define them.
- Obscuration, mirror sizes and bandwidths of the angles.
- FIG. 2 is a drawing. The patent has no plots.

## Notes

- The patent does not say for which object points it gives the largest incidence. This file takes
  the middle of the field. A first version took the whole field, which gives up to 1 degree more,
  17.3 on M5, while the text says twice that the largest is about 16.
- **The table is too coarse for the wavefront error.** The rotations are printed to 0.001 degrees.
  A change of 0.0004 degrees in M6 alone moves the wavefront error by more than 0.5 waves. Expect
  `rms` to fail in a correct program.
- A second AI compared the numbers with the source and found no mistake.
