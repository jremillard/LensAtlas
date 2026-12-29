# Close-up camera for a touch sensor, freeform prism and 5 lenses

- lens: US12554188B2/example-1
- source: US12554188B2
- example: Working Example 1, tables 1 to 5
- type: camera lens
- elements: 6
- surfaces: XY polynomial, sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat wide-angle camera that looks at the surface of a clear block from close by, for a sensor
that sees what touches the block. By Panasonic, from the patent "Optical system, imaging device,
optical contact sensor, and image-projecting device". The light passes the clear block and enters a
prism with a mirror and a second, freeform mirror inside. An image forms between the second mirror
and the last surface of the prism, and 5 lenses carry it on to the sensor. The sensor lies beside
the axis, and the seen field of about 15 mm by 20 mm begins almost at the axis too. The prism turns
the light by 90 degrees, so the camera sits beside the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  r² = x² + y² and c = 1/radius.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent prints tilts α (about x) and β (about y). They have the opposite sign here. Only with
  this sign do the printed places and angles come out.
- The empty help surfaces of the patent (3, 5, 7, 8, 9, 11, 12 and the last one) are coordinate
  breaks here or are left out. Where the patent says "Decenter and return", the surface is shifted
  and turned, and then the axes go back.
- Index and Abbe number are at the d line.

## System

- Object: a plane in a clear material with the index 1.40000 and the Abbe number 50.00, 1.1000
  before surface 2, square to the first z axis.
- Stop: surface 25, diameter 0.55.
- Image: the last surface. The used part goes from -0.758 to 0.758 in x and from -2.688 to 0 in y.
- Fields of the patent, as points (x, y) on the image in mm: f1 (0, 0), f2 (0, -2.688), f3 (0.758,
  0), f4 (0.758, -2.688).
- Object points in mm that belong to them, computed backwards from the image, |x| and y: f1 (0.000,
  -1.038), f2 (0.000, -21.073), f3 (5.932, -2.056), f4 (7.962, -23.019).
- Wavelengths: 0.5876 um. The main one is 0.5876 um. The patent names no other.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.5000 | 1.50000 / 50.00 | contact surface of the clear block |
| 3 | sphere | infinity | 3.4000 | air | second surface of the block |
| 4 | coordinate break |  | 0 |  |  |
| 5 | coordinate break |  | 4.960 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 6.7941 | 0 | 1.53996 / 59.46 | prism, first surface |
| 8 | coordinate break |  | -0.2858 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0 | mirror | prism, first mirror |
| 11 | coordinate break |  | -6.0000 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | 2.1189 | 0 | mirror | prism, second mirror |
| 14 | coordinate break |  | 6.0000 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | -3.5648 | 0 | air | prism, last surface |
| 17 | coordinate break |  | 0.4500 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | -4.4200 | 0.6425 | 1.98613 / 16.48 |  |
| 20 | sphere | 2.9388 | 0.2658 | air |  |
| 21 | sphere | 15.0545 | 1.3829 | 2.00100 / 29.13 |  |
| 22 | sphere | -2.9162 | 0.1000 | air |  |
| 23 | sphere | 2.133 | 1.5956 | 1.72916 / 54.67 |  |
| 24 | sphere | -6.3610 | 0.1000 | air |  |
| 25 | sphere | infinity | 0.7698 | air | stop |
| 26 | sphere | -1.5540 | 0.5000 | 1.98613 / 16.48 |  |
| 27 | sphere | -4.0666 | 0.9964 | air |  |
| 28 | sphere | 33.1042 | 2.1989 | 1.77250 / 49.62 |  |
| 29 | sphere | -5.2130 | 0.1000 | air |  |
| 30 | sphere | infinity | 0.5000 | 1.51680 / 64.17 |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity | 0.4000 | air |  |
| 33 | sphere | infinity |  |  | image, the sensor |

Materials are index / Abbe number.

| term | surface 7 | surface 13 | surface 16 |
|---|---|---|---|
| K | 0 | -0.9081 | 0 |
| x^2 y^0 | -1.27203E-01 | -9.85484E-02 | 3.03205E-01 |
| x^0 y^2 | 3.31013E-01 | -1.45441E-01 | 2.45521E-01 |
| x^4 y^0 | 5.57049E-04 | -4.54611E-03 | 3.54519E-02 |
| x^2 y^2 | -1.21083E-02 | -3.56076E-03 | -5.70483E-02 |
| x^0 y^4 | -1.73538E-02 | -4.76945E-04 | -1.65859E-02 |
| x^6 y^0 | -5.00000E-04 | 8.97249E-05 | 2.96051E-03 |
| x^4 y^2 | 8.04922E-04 | 9.66777E-05 | -3.81554E-04 |
| x^2 y^4 | 2.06341E-04 | -3.65566E-05 | 6.98672E-03 |
| x^0 y^6 | 3.86766E-04 | -2.88923E-05 | 1.31335E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -75.00 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 75.00 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -5.940 | -77.09 | 0 | 0 | decenter first |
| 8 | 0 | 5.940 | 77.09 | 0 | 0 | tilts first |
| 9 | 0 | 0 | 0 | 45.00 | 0 | decenter first |
| 11 | 0 | 0 | 0 | 45.00 | 0 | decenter first |
| 12 | 0 | 1.735 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -1.735 | 0 | 0 | 0 | tilts first |
| 15 | 0 | 1.169 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -1.169 | 0 | 0 | 0 | tilts first |
| 18 | 0 | 2.677 | 0 | 0 | 0 | decenter first |
| 31 | 0 | -0.500 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| H1o | width of the object at the near side, 2 x | f3 and its mirror image | 11.848 | mm | 0.03 | printed | table 26, H1o |
| H2o | width of the object at the far side, 2 x | f4 and its mirror image | 15.859 | mm | 0.07 | printed | table 26, H2o |
| Vo | length of the object between f1 and f2 | f1, f2 | 20.012 | mm | 0.03 | printed | table 26, Vo |
| H1i | width between the rays on surface 3 | f3 and its mirror image | 9.178 | mm | 0.02 | printed | table 26, H1i |
| H2i | width between the rays on surface 3 | f4 and its mirror image | 2.896 | mm | 0.01 | printed | table 26, H21 |
| Vi | distance of the rays on surface 3 | f1, f2 | 3.768 | mm | 0.01 | printed | table 26, Vi |
| ang_o | angle of the middle ray to the object normal, in the material of the object | f4 | 78.128 | deg | 0.6 | printed | table 26, ωo |
| ang_i | angle of the middle ray to the normal inside the block, at surface 3 | f4 | 14.888 | deg | 0.05 | printed | table 26, ωi |
| i1 | angle of incidence of the middle ray on the mirror, surface 10 | f3 or its mirror image, the smaller | 35.390 | deg | 0.03 | printed | table 26, i1 |
| i2 | angle of incidence of the middle ray on the mirror, surface 10 | f4 or its mirror image, the smaller | 59.598 | deg | 0.03 | printed | table 26, i2 |
| i3 | angle of incidence of the middle ray on the mirror, surface 10 | f3 or its mirror image, the larger | 70.848 | deg | 0.03 | printed | table 26, i3 |
| i4 | angle of incidence of the middle ray on the mirror, surface 10 | f4 or its mirror image, the larger | 74.612 | deg | 0.03 | printed | table 26, i4 |
| place_X | distance of the point (0, 0) on the image from the object point f1 along the first z axis | f1 | 6.784 | mm | 0.01 | printed | table 26, X |
| place_Y | distance of the point (0, 0) on the image from the object point f1 along the first y axis | f1 | 6.980 | mm | 0.01 | printed | table 26, Y |
| place_Z | distance of the point (0, 0) on the image from the object point f1 along the first x axis | f1 | 10.000 | mm | 0.01 | printed | table 26, Z |

## Printed but not compared

- The remaining values of table 26, such as the angles θ and the path lengths La and Lb, and the
  ratios of the conditions.
- The contrast (MTF) at 60 line pairs per mm: only as curves in figures 20 to 24.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The middle rays (through the middle of the stop) were traced backwards from the image and
  forwards again. They agree with the printed sizes and angles of table 26, mostly to four digits.
- At the d line the rays of one image point spread over 6 to 86 um (rms, one direction) on the
  object, through the full stop. The object is about 8 times as large as the image.
- A trap for ray tracers: the formula of surface 7 bends back outside the part that is used, so some
  rays cross it twice. The right crossings, in the axes of that surface, are at (x, y, z): f1
  (0.000, 3.911, 3.626), f2 (0.000, 2.373, 1.811), f3 (2.703, 4.241, 3.391), f4 (1.181, 2.489,
  1.798). The sign of x is left out.
- The field is not symmetric on the plane mirror: the angles for the left and the right half differ.
  The table gives one value for each.
- Table 2 gives -2.680 as the lowest y of the image, table 26 (L2) and table 27 give -2.688. The
  values of table 26 belong to -2.688.
- Working Example 4 is not here. Its last two lenses have impossible glass data in table 16 (Abbe
  numbers 162.1 and 359.5, one negative index), and no reading of its folding mirror gives the
  printed sizes.
