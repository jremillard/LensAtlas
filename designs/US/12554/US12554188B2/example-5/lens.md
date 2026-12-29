# Close-up camera for a touch sensor, freeform prism and 7 lenses

- lens: US12554188B2/example-5
- source: US12554188B2
- example: Working Example 5, tables 21 to 25
- type: camera lens
- elements: 8
- surfaces: XY polynomial, even asphere, sphere, mirror, tilted and decentered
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
and the last surface of the prism, and 7 lenses carry it on to the sensor. The sensor lies beside
the axis, and the seen field of about 15 mm by 20 mm begins almost at the axis too. The block stands
straight, and the camera sits below the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  r² = x² + y² and c = 1/radius. The aspheres have A4 r^4 in place of the sum.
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

- Object: a plane in a clear material with the index 1.40000 and the Abbe number 50.00, 1.6000
  before surface 2, square to the first z axis.
- Stop: surface 19, diameter 1.04.
- Image: the last surface. The used part goes from -0.758 to 0.758 in x and from -2.688 to 0 in y.
- Fields of the patent, as points (x, y) on the image in mm: f1 (0, 0), f2 (0, -2.688), f3 (0.758,
  0), f4 (0.758, -2.688).
- Object points in mm that belong to them, computed backwards from the image, |x| and y: f1 (0.000,
  -2.788), f2 (0.000, -23.599), f3 (8.106, -3.073), f4 (7.525, -25.712).
- Wavelengths: 0.5876 um. The main one is 0.5876 um. The patent names no other.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.5000 | 1.50000 / 50.00 | contact surface of the clear block |
| 3 | sphere | infinity | 10.5000 | air | second surface of the block |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 9.0201 | 6.5276 | 1.53113 / 55.75 | prism, first surface |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0 | mirror | prism, first mirror |
| 8 | coordinate break |  | -7.3377 |  |  |
| 9 | XY polynomial | 7.3227 | 9.6356 | mirror | prism, second mirror |
| 10 | XY polynomial | 5.3640 | 1.0901 | air | prism, last surface |
| 11 | sphere | -24.6445 | 0.6013 | 1.82558 / 31.15 |  |
| 12 | sphere | 4.8000 | 0.8773 | air |  |
| 13 | sphere | -43.8914 | 2.0308 | 1.81498 / 30.34 |  |
| 14 | sphere | -5.9294 | 1.7996 | air |  |
| 15 | sphere | -44.0398 | 1.7123 | 1.49552 / 69.47 |  |
| 16 | sphere | -4.8180 | 0.5884 | air |  |
| 17 | sphere | 5.5918 | 1.6027 | 1.76237 / 50.53 |  |
| 18 | sphere | -9.7562 | 0.1000 | air |  |
| 19 | sphere | infinity | 0.1203 | air | stop |
| 20 | sphere | -6.3563 | 1.0000 | 1.82620 / 24.32 |  |
| 21 | sphere | 6.7941 | 1.5061 | air |  |
| 22 | sphere | 6.0880 | 2.5825 | 1.65679 / 58.10 |  |
| 23 | sphere | -10.3892 | 1.5710 | air |  |
| 24 | even asphere | 7.5543 | 2.0525 | 1.53113 / 55.75 |  |
| 25 | even asphere | -5.1019 | 0.1169 | air |  |
| 26 | coordinate break |  | 1.0000 |  |  |
| 27 | sphere | infinity |  |  | image, the sensor |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 24 | 0 | -1.53380E-02 |
| 25 | 0 | 3.75689E-03 |

| term | surface 9 | surface 10 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 1.09596E-02 | 9.50547E-02 |
| x^0 y^2 | -1.02659E-03 | 3.09512E-02 |
| x^4 y^0 | 8.35975E-04 | -1.97607E-02 |
| x^2 y^2 | 7.36436E-04 | -2.80964E-02 |
| x^0 y^4 | 6.11852E-04 | -1.40885E-02 |
| x^6 y^0 | -2.35816E-04 | 1.56554E-03 |
| x^4 y^2 | -2.21748E-04 | 1.24734E-03 |
| x^2 y^4 | -9.52163E-05 | 1.87230E-03 |
| x^0 y^6 | -4.09755E-05 | 4.30495E-04 |
| x^8 y^0 | 8.75659E-06 |  |
| x^6 y^2 | 3.44281E-05 |  |
| x^4 y^4 | 9.10694E-06 |  |
| x^2 y^6 | 3.04680E-06 |  |
| x^0 y^8 | 8.85136E-07 |  |
| x^8 y^2 | -1.07423E-06 |  |
| x^6 y^4 | -8.07750E-07 |  |
| x^4 y^6 | -1.24830E-07 |  |
| x^2 y^8 | -4.50608E-08 |  |
| x^0 y^10 | -9.83259E-09 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -90.000 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 90.000 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -45.000 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -45.000 | 0 | 0 | decenter first |
| 26 | 0 | -1.49687 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| H1o | width of the object at the near side, 2 x | f3 and its mirror image | 16.2124 | mm | 0.03 | printed | table 26, H1o |
| H2o | width of the object at the far side, 2 x | f4 and its mirror image | 15.0487 | mm | 0.07 | printed | table 26, H2o |
| Vo | length of the object between f1 and f2 | f1, f2 | 20.8099 | mm | 0.03 | printed | table 26, Vo |
| H1i | width between the rays on surface 3 | f3 and its mirror image | 13.7088 | mm | 0.02 | printed | table 26, H1i |
| H2i | width between the rays on surface 3 | f4 and its mirror image | 5.85448 | mm | 0.01 | printed | table 26, H21 |
| Vi | distance of the rays on surface 3 | f1, f2 | 4.65517 | mm | 0.01 | printed | table 26, Vi |
| ang_o | angle of the middle ray to the object normal, in the material of the object | f4 | 76.0613 | deg | 0.6 | printed | table 26, ωo |
| ang_i | angle of the middle ray to the normal inside the block, at surface 3 | f4 | 15.7541 | deg | 0.05 | printed | table 26, ωi |
| i1 | angle of incidence of the middle ray on the mirror, surface 7 | f3 | 26.2963 | deg | 0.03 | printed | table 26, i1 |
| i2 | angle of incidence of the middle ray on the mirror, surface 7 | f4 | 27.8905 | deg | 0.03 | printed | table 26, i2 |
| i3 | angle of incidence of the middle ray on the mirror, surface 7 | f3 | 26.2963 | deg | 0.03 | printed | table 26, i3 |
| i4 | angle of incidence of the middle ray on the mirror, surface 7 | f4 | 27.8905 | deg | 0.03 | printed | table 26, i4 |
| place_Y | distance of the point (0, 0) on the image from the object point f1 along the first z axis | f1 | 9.62445 | mm | 0.01 | printed | table 26, Y |
| place_Z | distance of the point (0, 0) on the image from the object point f1 along the first y axis | f1 | 36.4371 | mm | 0.01 | printed | table 26, Z |

## Printed but not compared

- The remaining values of table 26, such as the angles θ and the path lengths La and Lb, and the
  ratios of the conditions.
- The contrast (MTF) at 60 line pairs per mm: only as curves in figures 20 to 24.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The middle rays (through the middle of the stop) were traced backwards from the image and
  forwards again. They agree with the printed sizes and angles of table 26, mostly to four digits.
- `ang_o` stays as printed. The trace gives 76.26 deg. All sizes that belong to it fit much better,
  so the patent may measure it a little differently.
- At the d line the rays of one image point spread over 4 to 56 um (rms, one direction) on the
  object, through the full stop. The object is about 11 times as large as the image.
- Table 24 prints the coefficient of x^4 as "-1.976076-02". It is read as -1.97607E-02, with the
  last "6" as a misprint of the E.
- Table 26 gives X as 0, because the camera lies in the middle of the field.
- Table 22 gives -2.680 as the lowest y of the image, table 26 (L2) and table 27 give -2.688. The
  values of table 26 belong to -2.688.
