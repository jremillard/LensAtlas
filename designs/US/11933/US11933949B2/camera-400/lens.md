# Folded phone camera with two prisms, 1 lens, 18.36 mm, f/2.3

- lens: US11933949B2/camera-400
- source: US11933949B2
- example: camera 400, tables 1, 5A, 5B, 5C, 5D, 5E, 5F, 5G, 5H, 5I, 5J, 5K
- type: telephoto lens
- elements: 3
- surfaces: conic, asphere, freeform XY polynomial, freeform Zernike, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.36
- f_number: 2.3
- half_field_deg: 7.8
- wavelength_um: 0.5876
- reading: AI

## Description

A flat camera for a phone by Apple Inc., from the patent "Freeform folded optical system". One lens
is followed by two prisms. The light is reflected twice in each prism, once by total reflection at a
face that it also passes through. All six faces of the prisms are freeform: four are XY polynomials,
the two between the prisms have Zernike terms.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it. Total reflection counts as a mirror.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- Zernike terms: the sum of the coefficients times Z_j(u, t) is added to the conic, with u =
  r/r_norm and t the angle from the x axis. Z_j = R_n^m(u) cos(m t) or R_n^m(u) sin(m t), with R_n^m
  = 1 at u = 1. The order `codev` counts n = 0, 1, 2 and so on; within one n first cos(n t),
  cos((n-2) t) and so on down to m = 0 or 1, then sin with rising m. So Z4 = u² cos 2t, Z5 = 2u² -
  1, Z6 = u² sin 2t.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 7.9826.
- Fields, field angle in deg as (x, y): (0, 0), (3.12, 2.34), (3.12, -2.34), (6.24, 4.68), (6.24,
  -4.68).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop |
| 2 | even asphere | 10.031 | 1.2612 | 1.544 / 55.97 | L1R1 in the patent, element 1 |
| 3 | even asphere | 22229 | 0.1719 | air | L1R2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.544 / 55.97 | P1S1 in the patent, element 2, prism 1 |
| 6 | coordinate break |  | 3.0117 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | P1S2 in the patent |
| 9 | coordinate break |  | -3.0117 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | P1S1 in the patent, the same face as surface 5, total reflection |
| 12 | coordinate break |  | 1.5788 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | -6.3097 | 0 | air | P1S3 in the patent |
| 15 | coordinate break |  | -1.3399 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -6.7292 | 0 | 1.671 / 19.23 | P2S1 in the patent, element 3, prism 2 |
| 18 | coordinate break |  | 2.6278 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | P2S2 in the patent, total reflection |
| 21 | coordinate break |  | -1.9939 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | P2S3 in the patent |
| 24 | coordinate break |  | 1.9939 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | P2S2 in the patent, the same face as surface 20 |
| 27 | coordinate break |  | 2.7002 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.2896E-05 | -1.6868E-06 | 5.3139E-08 | -4.0851E-09 |
| 3 | 0 | 3.5394E-05 | -2.1342E-06 | 7.8283E-08 | -3.6425E-09 |

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm |  |  |  | 6.0000 | 7.5000 |  |  |  |
| order |  |  |  | codev | codev |  |  |  |
| x^2 y^0 | -4.5543E-04 | -1.6273E-03 | -4.5543E-04 |  |  | 6.9182E-03 | 8.1546E-03 | 6.9182E-03 |
| x^0 y^2 | 6.4053E-04 | -2.4812E-03 | 6.4053E-04 |  |  | 1.6072E-02 | 2.9680E-02 | 1.6072E-02 |
| x^2 y^1 | -2.3979E-04 | 2.2888E-05 | -2.3979E-04 |  |  | -2.0157E-03 | -2.5720E-03 | -2.0157E-03 |
| x^0 y^3 | 1.9895E-04 | 3.2143E-04 | 1.9895E-04 |  |  | 2.7670E-04 | -7.8572E-04 | 2.7670E-04 |
| x^4 y^0 | -3.9579E-06 | -5.7852E-06 | -3.9579E-06 |  |  | 5.0748E-05 | -7.0060E-07 | 5.0748E-05 |
| x^2 y^2 | 3.0698E-08 | -2.6798E-05 | 3.0698E-08 |  |  | 1.9051E-04 | 4.3181E-04 | 1.9051E-04 |
| x^0 y^4 | -2.2450E-05 | -3.9699E-06 | -2.2450E-05 |  |  | -8.6587E-05 | -3.9084E-05 | -8.6587E-05 |
| x^4 y^1 | 2.8192E-06 | -1.3602E-07 | 2.8192E-06 |  |  | 3.0146E-06 | 2.3016E-05 | 3.0146E-06 |
| x^2 y^3 | -2.7515E-06 | -2.4113E-06 | -2.7515E-06 |  |  | -3.5129E-05 | -8.0333E-05 | -3.5129E-05 |
| x^0 y^5 | 2.0284E-06 | 9.6929E-07 | 2.0284E-06 |  |  | -5.6475E-06 | -9.3595E-06 | -5.6475E-06 |
| x^6 y^0 | 4.4608E-07 | 3.1876E-07 | 4.4608E-07 |  |  | 9.4523E-07 | -1.1998E-06 | 9.4523E-07 |
| x^4 y^2 | -8.2259E-07 | 8.8558E-08 | -8.2259E-07 |  |  | -6.7788E-06 | -1.7497E-05 | -6.7788E-06 |
| x^2 y^4 | 2.4269E-08 | -5.4202E-08 | 2.4269E-08 |  |  | 2.4293E-06 | 6.4297E-06 | 2.4293E-06 |
| x^0 y^6 | -2.0299E-07 | 1.4351E-07 | -2.0299E-07 |  |  | 1.2289E-07 | 1.4123E-06 | 1.2289E-07 |
| x^6 y^1 | -1.5154E-07 | -2.0160E-08 | -1.5154E-07 |  |  | 2.4807E-07 | 4.3808E-07 | 2.4807E-07 |
| x^4 y^3 | 9.0080E-08 | -3.0249E-08 | 9.0080E-08 |  |  | 2.7042E-06 | 3.5705E-06 | 2.7042E-06 |
| x^2 y^5 | -2.2847E-08 | -9.1154E-08 | -2.2847E-08 |  |  | 4.1284E-07 | 2.3803E-07 | 4.1284E-07 |
| x^0 y^7 | 1.7511E-08 | -3.5094E-08 | 1.7511E-08 |  |  | 2.6102E-07 | 2.4785E-07 | 2.6102E-07 |
| x^8 y^0 | -4.9405E-09 | -1.3766E-08 | -4.9405E-09 |  |  | 2.0806E-07 | 9.5021E-08 | 2.0806E-07 |
| x^6 y^2 | 2.3692E-08 | -2.4974E-08 | 2.3692E-08 |  |  | -4.1283E-07 | -6.6709E-08 | -4.1283E-07 |
| x^4 y^4 | -1.6216E-08 | -4.1940E-08 | -1.6216E-08 |  |  | -2.8925E-07 | -2.4073E-07 | -2.8925E-07 |
| x^2 y^6 | -5.1094E-09 | -3.7645E-08 | -5.1094E-09 |  |  | -3.4697E-08 | -6.7071E-08 | -3.4697E-08 |
| x^0 y^8 | -2.0773E-09 | -1.2102E-08 | -2.0773E-09 |  |  | -2.8260E-08 | -3.8233E-08 | -2.8260E-08 |
| Z1 |  |  |  | 4.8394E-01 | 2.3755E+00 |  |  |  |
| Z3 |  |  |  | 4.8168E-01 | 1.1681E+00 |  |  |  |
| Z4 |  |  |  | 2.1211E-01 | 9.5930E-01 |  |  |  |
| Z5 |  |  |  | 8.1466E-01 | 4.1826E-01 |  |  |  |
| Z9 |  |  |  | -4.5111E-02 | 8.8117E-01 |  |  |  |
| Z10 |  |  |  | 3.8402E-01 | -6.0724E-01 |  |  |  |
| Z11 |  |  |  | 4.6161E-02 | -5.4366E-01 |  |  |  |
| Z12 |  |  |  | -2.2978E-02 | 4.5785E-01 |  |  |  |
| Z13 |  |  |  | 1.4383E-01 | 2.3040E-01 |  |  |  |
| Z19 |  |  |  | -1.8961E-02 | 4.7024E-01 |  |  |  |
| Z20 |  |  |  | 1.0007E-01 | -1.1643E+00 |  |  |  |
| Z21 |  |  |  | 1.3601E-01 | 4.0108E+00 |  |  |  |
| Z22 |  |  |  | 6.2411E-01 | 6.6523E+00 |  |  |  |
| Z23 |  |  |  | -7.9147E-02 | -4.6990E-01 |  |  |  |
| Z24 |  |  |  | 6.4665E-02 | 1.6282E-01 |  |  |  |
| Z25 |  |  |  | 1.2522E-02 | 1.6400E-01 |  |  |  |
| Z33 |  |  |  | 1.4510E-02 | 1.5319E-01 |  |  |  |
| Z34 |  |  |  | -2.1825E-02 | -3.4682E-01 |  |  |  |
| Z35 |  |  |  | 7.9700E-02 | 9.0065E-01 |  |  |  |
| Z36 |  |  |  | -4.9564E-01 | -7.9447E+00 |  |  |  |
| Z37 |  |  |  | -4.3220E-01 | -6.4993E+00 |  |  |  |
| Z38 |  |  |  | 1.6732E-01 | 7.7843E-01 |  |  |  |
| Z39 |  |  |  | -7.9496E-02 | -1.1310E-01 |  |  |  |
| Z40 |  |  |  | 5.2080E-02 | -3.4355E-02 |  |  |  |
| Z41 |  |  |  | -2.1835E-02 | 2.9440E-02 |  |  |  |
| Z51 |  |  |  | 2.4908E-03 | -4.7922E-03 |  |  |  |
| Z52 |  |  |  | 1.1218E-02 | 4.5851E-02 |  |  |  |
| Z53 |  |  |  | 2.8213E-03 | -6.5913E-03 |  |  |  |
| Z54 |  |  |  | -6.5446E-02 | -8.6574E-01 |  |  |  |
| Z55 |  |  |  | 1.6333E-01 | 3.9292E+00 |  |  |  |
| Z56 |  |  |  | 1.4409E-01 | 1.8646E+00 |  |  |  |
| Z57 |  |  |  | -6.2183E-02 | -4.6809E-01 |  |  |  |
| Z58 |  |  |  | 1.7172E-02 | -3.2108E-02 |  |  |  |
| Z59 |  |  |  | -1.2107E-02 | -3.2491E-02 |  |  |  |
| Z60 |  |  |  | 8.6648E-03 | 8.6424E-04 |  |  |  |
| Z61 |  |  |  | -5.0489E-03 | 3.4461E-04 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.8396 | 8.2004 | 0 | 0 | decenter first |
| 6 | 0 | 2.8396 | -8.2004 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -21.657 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21.657 | 0 | 0 | tilts first |
| 10 | 0 | -2.8396 | 8.2004 | 0 | 0 | decenter first |
| 12 | 0 | 2.8396 | -8.2004 | 0 | 0 | tilts first |
| 13 | 0 | -7.4975 | 57.494 | 0 | 0 | decenter first |
| 15 | 0 | 7.4975 | -57.494 | 0 | 0 | tilts first |
| 16 | 0 | -6.2664 | 65.148 | 0 | 0 | decenter first |
| 18 | 0 | 6.2664 | -65.148 | 0 | 0 | tilts first |
| 19 | 0 | -11.940 | 6.0616 | 0 | 0 | decenter first |
| 21 | 0 | 11.940 | -6.0616 | 0 | 0 | tilts first |
| 22 | 0 | -14.589 | -26.513 | 0 | 0 | decenter first |
| 24 | 0 | 14.589 | 26.513 | 0 | 0 | tilts first |
| 25 | 0 | -11.940 | 6.0616 | 0 | 0 | decenter first |
| 27 | 0 | 11.940 | -6.0616 | 0 | 0 | tilts first |
| 28 | 0 | -12.624 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in y of the chief ray over the tangent of the y field angle, for small angles | 18.36 | mm | 0.073 | printed | table 1 |
| cx | middle of the image: height of the chief ray of the field (0, 0) from the vertex of the last surface | field (0, 0) deg | 0 | mm | 0.01 | printed | table 5D |

## Printed but not compared

- Half of the image diagonal (2.52 mm) and half of the field angle (7.8 deg), table 1: they belong
  together only roughly, because the image is distorted.
- Plots of the sharpness (MTF) against the focus, and of the distortion: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The ray through the middle of the stop meets the image within 0.002 mm of its printed
  middle.
- Corrected: the patent prints the tilts of P1S2 as -2.1657E-01, P1S3 as 5.7494E-01, P2S1 as
  6.5148E-01, P2S3 as -2.6513E-01. The other cameras of the patent have angles of 20 to 70 degrees
  for these faces. With E+01 instead of E-01 the ray through the middle meets the printed middle of
  the image, and the image is sharp.
- The patent gives the place of every face in one coordinate system, with an angle. Here each face
  has a coordinate break in front that takes it there, and one behind that goes back. So the printed
  numbers are kept; only the thicknesses are differences of the printed z.
- The patent does not say how the angle is meant. A positive angle turns the axis of the face
  towards -y; only so does the light reach the image.
- The numbers of the Zernike terms follow the CODE V order ("order" is `codev`), not the Noll or
  fringe order. The patent does not name an order. With this one all cameras are sharp.
- Camera-200 of the patent is left out: the table of its face P2S1 does not list the terms ZP1, ZP3
  and ZP4, which the other cameras have, and the image is blurred by 0.75 mm.
- US12782695B2 is of the same family and has the same cameras.
- The drawings show an infrared filter in front of the sensor, but no table gives its numbers. So it
  is not in this file. Without it the light is sharpest 0.09 mm in front of the image plane, with an
  RMS blur below 0.001 mm. In the plane the blur is 0.014 mm. A thin plate of glass would move the
  sharpest point into the plane.
