# Close-up camera for a touch sensor, freeform prism and 5 lenses

- lens: US12554188B2/example-2
- source: US12554188B2
- example: Working Example 2, tables 6 to 10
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
  -1.419), f2 (0.000, -21.410), f3 (7.026, -1.864), f4 (7.511, -23.731).
- Wavelengths: 0.5876 um. The main one is 0.5876 um. The patent names no other.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.5000 | 1.50000 / 50.00 | contact surface of the clear block |
| 3 | sphere | infinity | 3.4000 | air | second surface of the block |
| 4 | coordinate break |  | 0 |  |  |
| 5 | coordinate break |  | 10.000 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 15.3350 | 0 | 1.53996 / 59.46 | prism, first surface |
| 8 | coordinate break |  | -5.1918 |  |  |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0 | mirror | prism, first mirror |
| 11 | coordinate break |  | -6.0000 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | 2.6025 | 0 | mirror | prism, second mirror |
| 14 | coordinate break |  | 6.0000 |  |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | 1.6633 | 0.1763 | air | prism, last surface |
| 17 | sphere | 6.9281 | 1.5288 | 1.98613 / 16.48 |  |
| 18 | sphere | 3.1992 | 0.1117 | air |  |
| 19 | sphere | 3.4561 | 1.2556 | 1.80420 / 46.50 |  |
| 20 | sphere | -2.6640 | 0.1000 | air |  |
| 21 | sphere | 2.9492 | 0.9373 | 1.95375 / 32.32 |  |
| 22 | sphere | 47.3943 | 0.1037 | air |  |
| 23 | sphere | infinity | 0.1297 | air | stop |
| 24 | sphere | -5.1387 | 0.5000 | 1.98613 / 16.48 |  |
| 25 | sphere | 22.5343 | 1.5509 | air |  |
| 26 | sphere | 12.4331 | 1.2546 | 1.80420 / 46.50 |  |
| 27 | sphere | -16.9155 | 1.4513 | air |  |
| 28 | coordinate break |  | 0.9000 |  |  |
| 29 | sphere | infinity |  |  | image, the sensor |

Materials are index / Abbe number.

| term | surface 7 | surface 13 | surface 16 |
|---|---|---|---|
| K | 0 | -0.8992 | 0 |
| x^2 y^0 | -1.31856E-01 | -4.58811E-02 | -5.91757E-02 |
| x^0 y^2 | -4.17143E-02 | -1.09982E-01 | -2.33635E-01 |
| x^4 y^0 | -3.13758E-03 | -6.09623E-03 | -6.81345E-02 |
| x^2 y^2 | 1.24457E-03 | -3.14708E-03 | -7.20633E-02 |
| x^0 y^4 | 1.51304E-04 | 8.47765E-05 | -1.40504E-02 |
| x^6 y^0 | -2.61229E-04 | 3.60036E-04 | 3.02520E-02 |
| x^4 y^2 | 5.35745E-05 | 2.34899E-04 | 4.02786E-03 |
| x^2 y^4 | -8.47970E-06 | 3.82494E-06 | 4.80897E-03 |
| x^0 y^6 | -5.72276E-07 | -2.13004E-05 | 3.02311E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -75.00 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 75.00 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -10.000 | -45.00 | 0 | 0 | decenter first |
| 8 | 0 | 10.000 | 45.00 | 0 | 0 | tilts first |
| 9 | 0 | 0 | 0 | 45.00 | 0 | decenter first |
| 11 | 0 | 0 | 0 | 45.00 | 0 | decenter first |
| 12 | 0 | 3.961 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -3.961 | 0 | 0 | 0 | tilts first |
| 15 | 0 | 5.393 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -0.730 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| H1o | width of the object at the near side, 2 x | f3 and its mirror image | 14.0519 | mm | 0.03 | printed | table 26, H1o |
| H2o | width of the object at the far side, 2 x | f4 and its mirror image | 15.0307 | mm | 0.07 | printed | table 26, H2o |
| Vo | length of the object between f1 and f2 | f1, f2 | 20.0074 | mm | 0.03 | printed | table 26, Vo |
| H1i | width between the rays on surface 3 | f3 and its mirror image | 11.3827 | mm | 0.02 | printed | table 26, H1i |
| H2i | width between the rays on surface 3 | f4 and its mirror image | 3.87148 | mm | 0.01 | printed | table 26, H21 |
| Vi | distance of the rays on surface 3 | f1, f2 | 3.60413 | mm | 0.01 | printed | table 26, Vi |
| ang_o | angle of the middle ray to the object normal, in the material of the object | f4 | 78.4574 | deg | 0.6 | printed | table 26, ωo |
| ang_i | angle of the middle ray to the normal inside the block, at surface 3 | f4 | 12.7354 | deg | 0.05 | printed | table 26, ωi |
| i1 | angle of incidence of the middle ray on the mirror, surface 10 | f3 or its mirror image, the smaller | 41.2545 | deg | 0.03 | printed | table 26, i1 |
| i2 | angle of incidence of the middle ray on the mirror, surface 10 | f4 or its mirror image, the smaller | 60.8225 | deg | 0.03 | printed | table 26, i2 |
| i3 | angle of incidence of the middle ray on the mirror, surface 10 | f3 or its mirror image, the larger | 70.5294 | deg | 0.03 | printed | table 26, i3 |
| i4 | angle of incidence of the middle ray on the mirror, surface 10 | f4 or its mirror image, the larger | 74.4594 | deg | 0.03 | printed | table 26, i4 |
| place_X | distance of the point (0, 0) on the image from the object point f1 along the first z axis | f1 | 6.91762 | mm | 0.01 | printed | table 26, X |
| place_Y | distance of the point (0, 0) on the image from the object point f1 along the first y axis | f1 | 9.85538 | mm | 0.01 | printed | table 26, Y |
| place_Z | distance of the point (0, 0) on the image from the object point f1 along the first x axis | f1 | 10 | mm | 0.01 | printed | table 26, Z |

## Printed but not compared

- The remaining values of table 26, such as the angles θ and the path lengths La and Lb, and the
  ratios of the conditions.
- The contrast (MTF) at 60 line pairs per mm: only as curves in figures 20 to 24.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The middle rays (through the middle of the stop) were traced backwards from the image and
  forwards again. They agree with the printed sizes and angles of table 26, mostly to four digits.
- `ang_o` stays as printed. The trace gives 78.76 deg. All sizes that belong to it fit much better,
  so the patent may measure it a little differently.
- At the d line the rays of one image point spread over 2 to 86 um (rms, one direction) on the
  object, through the full stop. The object is about 9 times as large as the image.
- A trap for ray tracers: the formula of surface 7 bends back outside the part that is used, so some
  rays cross it twice. The right crossings, in the axes of that surface, are at (x, y, z): f1
  (0.000, 12.547, 1.468), f2 (0.000, 10.379, 0.593), f3 (2.446, 12.629, 1.107), f4 (1.255, 10.433,
  0.534). The sign of x is left out.
- The field is not symmetric on the plane mirror: the angles for the left and the right half differ.
  The table gives one value for each.
- Table 9 prints the coefficient of x^4 y^2 as "2.348995-04". It is read as 2.34899E-04, with the
  "5" as a misprint of the E.
- Table 7 gives -2.680 as the lowest y of the image, table 26 (L2) and table 27 give -2.688. The
  values of table 26 belong to -2.688.
