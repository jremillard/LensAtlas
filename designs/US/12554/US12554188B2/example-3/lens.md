# Close-up camera for a touch sensor, freeform prism and 5 lenses

- lens: US12554188B2/example-3
- source: US12554188B2
- example: Working Example 3, tables 11 to 15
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
- Stop: surface 23, diameter 0.6.
- Image: the last surface. The used part goes from -0.758 to 0.758 in x and from -2.688 to 0 in y.
- Fields of the patent, as points (x, y) on the image in mm: f1 (0, 0), f2 (0, -2.688), f3 (0.758,
  0), f4 (0.758, -2.688).
- Object points in mm that belong to them, computed backwards from the image, |x| and y: f1 (0.000,
  -0.978), f2 (0.000, -20.985), f3 (7.575, -1.486), f4 (7.515, -21.757).
- Wavelengths: 0.5876 um. The main one is 0.5876 um. The patent names no other.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.5000 | 1.50000 / 50.00 | contact surface of the clear block |
| 3 | sphere | infinity | 3.4000 | air | second surface of the block |
| 4 | coordinate break |  | 0 |  |  |
| 5 | coordinate break |  | 7.100 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 9.9183 | 0 | 1.53113 / 55.75 | prism, first surface |
| 8 | coordinate break |  | -2.2094 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0 | mirror | prism, first mirror |
| 11 | coordinate break |  | -2.9285 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | 1.7213 | 0 | mirror | prism, second mirror |
| 14 | coordinate break |  | 5.1279 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | 1.5580 | 0.1000 | air | prism, last surface |
| 17 | sphere | 6.3203 | 0.9012 | 1.84670 / 23.78 |  |
| 18 | sphere | 2.2517 | 0.1183 | air |  |
| 19 | sphere | 2.4029 | 0.9685 | 1.59841 / 61.52 |  |
| 20 | sphere | -2.3321 | 0.1000 | air |  |
| 21 | sphere | 3.3294 | 0.6109 | 1.72910 / 54.67 |  |
| 22 | sphere | -5.3532 | 0.1000 | air |  |
| 23 | sphere | infinity | 0.1449 | air | stop |
| 24 | sphere | -3.3080 | 0.3000 | 1.84670 / 23.78 |  |
| 25 | sphere | -14.5188 | 1.6663 | air |  |
| 26 | sphere | 14.4908 | 1.0358 | 1.72920 / 54.67 |  |
| 27 | sphere | -11.7456 | 0.8548 | air |  |
| 28 | coordinate break |  | 0.9000 |  |  |
| 29 | sphere | infinity |  |  | image, the sensor |

Materials are index / Abbe number.

| term | surface 7 | surface 13 | surface 16 |
|---|---|---|---|
| K | 0 | -0.9807 | 0 |
| x^2 y^0 | -1.30787E-01 | -8.31592E-02 | -3.57315E-01 |
| x^0 y^2 | 9.33704E-02 | -1.50479E-01 | -4.38301E-01 |
| x^4 y^0 | -1.34662E-03 | -7.27459E-03 | -1.73904E-02 |
| x^2 y^2 | 5.44212E-03 | -3.44476E-03 | -3.09876E-02 |
| x^0 y^4 | -2.46034E-03 | 1.49470E-03 | -6.24071E-03 |
| x^6 y^0 | -1.61314E-03 | 1.12549E-03 | -1.90917E-03 |
| x^4 y^2 | 1.08426E-03 | 1.91746E-04 | 7.42567E-03 |
| x^2 y^4 | -4.25943E-04 | -5.13801E-05 | -5.44288E-03 |
| x^0 y^6 | 8.81801E-05 | -9.59063E-05 | -3.87051E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -75.00 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 75.00 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -5.649 | -90.00 | 0 | 0 | decenter first |
| 8 | 0 | 5.649 | 90.00 | 0 | 0 | tilts first |
| 9 | 0 | 0 | 0 | 45.00 | 0 | decenter first |
| 11 | 0 | 0 | 0 | 45.00 | 0 | decenter first |
| 12 | 0 | 0.452 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.452 | 0 | 0 | 0 | tilts first |
| 15 | 0 | 0.980 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -0.551 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| H1o | width of the object at the near side, 2 x | f3 and its mirror image | 15.1432 | mm | 0.03 | printed | table 26, H1o |
| H2o | width of the object at the far side, 2 x | f4 and its mirror image | 15.0297 | mm | 0.07 | printed | table 26, H2o |
| Vo | length of the object between f1 and f2 | f1, f2 | 20.0086 | mm | 0.03 | printed | table 26, Vo |
| H1i | width between the rays on surface 3 | f3 and its mirror image | 11.9131 | mm | 0.02 | printed | table 26, H1i |
| H2i | width between the rays on surface 3 | f4 and its mirror image | 2.66994 | mm | 0.01 | printed | table 26, H21 |
| Vi | distance of the rays on surface 3 | f1, f2 | 4.12031 | mm | 0.01 | printed | table 26, Vi |
| ang_o | angle of the middle ray to the object normal, in the material of the object | f4 | 75.9404 | deg | 0.6 | printed | table 26, ωo |
| ang_i | angle of the middle ray to the normal inside the block, at surface 3 | f4 | 14.7878 | deg | 0.05 | printed | table 26, ωi |
| i1 | angle of incidence of the middle ray on the mirror, surface 10 | f3 or its mirror image, the smaller | 31.5079 | deg | 0.03 | printed | table 26, i1 |
| i2 | angle of incidence of the middle ray on the mirror, surface 10 | f4 or its mirror image, the smaller | 63.3597 | deg | 0.03 | printed | table 26, i2 |
| i3 | angle of incidence of the middle ray on the mirror, surface 10 | f3 or its mirror image, the larger | 74.426 | deg | 0.03 | printed | table 26, i3 |
| i4 | angle of incidence of the middle ray on the mirror, surface 10 | f4 or its mirror image, the larger | 81.4209 | deg | 0.03 | printed | table 26, i4 |
| place_X | distance of the point (0, 0) on the image from the object point f1 along the first z axis | f1 | 7 | mm | 0.01 | printed | table 26, X |
| place_Y | distance of the point (0, 0) on the image from the object point f1 along the first y axis | f1 | 5.18062 | mm | 0.01 | printed | table 26, Y |
| place_Z | distance of the point (0, 0) on the image from the object point f1 along the first x axis | f1 | 10 | mm | 0.01 | printed | table 26, Z |

## Printed but not compared

- The remaining values of table 26, such as the angles θ and the path lengths La and Lb, and the
  ratios of the conditions.
- The contrast (MTF) at 60 line pairs per mm: only as curves in figures 20 to 24.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The middle rays (through the middle of the stop) were traced backwards from the image and
  forwards again. They agree with the printed sizes and angles of table 26, mostly to four digits.
- `ang_o` stays as printed. The trace gives 76.48 deg. All sizes that belong to it fit much better,
  so the patent may measure it a little differently.
- At the d line the rays of one image point spread over 2 to 63 um (rms, one direction) on the
  object, through the full stop. The object is about 10 times as large as the image.
- A trap for ray tracers: the formula of surface 7 bends back outside the part that is used, so some
  rays cross it twice. The right crossings, in the axes of that surface, are at (x, y, z): f1
  (0.000, 5.188, 3.915), f2 (0.000, 3.712, 1.771), f3 (2.425, 5.490, 3.691), f4 (1.129, 3.792,
  1.760). The sign of x is left out.
- The field is not symmetric on the plane mirror: the angles for the left and the right half differ.
  The table gives one value for each.
- Table 11 prints the tilt of the help surface 3 as 75.00. It must be -75.00, as in the other
  examples: it undoes the tilt of surface 1. With it all values of table 26 fit.
- Table 12 gives -2.680 as the lowest y of the image, table 26 (L2) and table 27 give -2.688. The
  values of table 26 belong to -2.688.
