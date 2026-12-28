# Folded phone camera with two prisms, 1 lens, 17 mm, f/2.8

- lens: US11933949B2/camera-700
- source: US11933949B2
- example: camera 700, tables 1, 8A, 8B, 8C, 8D, 8E, 8F, 8G, 8H, 8I, 8J, 8K
- type: telephoto lens
- elements: 3
- surfaces: conic, asphere, freeform XY polynomial, freeform Zernike, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 2.8
- half_field_deg: 9.4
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
- Entrance pupil diameter 6.0714.
- Fields, field angle in deg as (x, y): (0, 0), (3.76, 2.82), (3.76, -2.82), (7.52, 5.64), (7.52,
  -5.64).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.35000 | air | stop |
| 2 | even asphere | 10.303 | 0.73293 | 1.589 / 61.14 | L1R1 in the patent, element 1 |
| 3 | even asphere | 399.88 | 0.17342 | air | L1R2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.544 / 55.96 | P1S1 in the patent, element 2, prism 1 |
| 6 | coordinate break |  | 2.31925 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | P1S2 in the patent |
| 9 | coordinate break |  | -2.31925 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | P1S1 in the patent, the same face as surface 5, total reflection |
| 12 | coordinate break |  | 0.54335 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | -5.4072 | 0 | air | P1S3 in the patent |
| 15 | coordinate break |  | 0.1004 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -5.1556 | 0 | 1.640 / 23.52 | P2S1 in the patent, element 3, prism 2 |
| 18 | coordinate break |  | 2.0505 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | P2S2 in the patent, total reflection |
| 21 | coordinate break |  | -1.9258 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | P2S3 in the patent |
| 24 | coordinate break |  | 1.9258 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | P2S2 in the patent, the same face as surface 20 |
| 27 | coordinate break |  | 2.3994 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.7141E-04 | -1.4999E-05 | 2.6285E-06 | 1.3792E-07 | -5.5907E-08 | 4.4768E-09 |
| 3 | 0 | -3.7221E-05 | -1.4028E-05 | 4.2961E-06 | -9.8908E-08 | -3.7433E-08 | 4.0716E-09 |

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm |  |  |  | 5.0000 | 6.2500 |  |  |  |
| order |  |  |  | codev | codev |  |  |  |
| x^2 y^0 | -7.9880E-03 | -5.7357E-03 | -7.9880E-03 |  |  | -1.1340E-02 | -1.3993E-02 | -1.1340E-02 |
| x^0 y^2 | -3.4768E-03 | -9.2301E-03 | -3.4768E-03 |  |  | 1.6512E-02 | 3.3766E-02 | 1.6512E-02 |
| x^2 y^1 | 6.0415E-04 | 3.6677E-04 | 6.0415E-04 |  |  | -2.7502E-04 | -5.8411E-04 | -2.7502E-04 |
| x^0 y^3 | 2.7953E-04 | 1.9103E-04 | 2.7953E-04 |  |  | -1.8888E-04 | -1.5314E-03 | -1.8888E-04 |
| x^4 y^0 | 1.4429E-04 | 6.5377E-05 | 1.4429E-04 |  |  | 2.1645E-04 | 3.6632E-04 | 2.1645E-04 |
| x^2 y^2 | -8.9651E-05 | -8.7112E-05 | -8.9651E-05 |  |  | -2.0331E-04 | -3.5607E-04 | -2.0331E-04 |
| x^0 y^4 | -4.9715E-05 | -5.2402E-05 | -4.9715E-05 |  |  | -1.4999E-04 | -1.7846E-04 | -1.4999E-04 |
| x^4 y^1 | 7.2540E-06 | 4.2696E-06 | 7.2540E-06 |  |  | -4.7643E-05 | -1.3935E-04 | -4.7643E-05 |
| x^2 y^3 | 8.6021E-06 | 7.2807E-07 | 8.6021E-06 |  |  | 2.0657E-05 | 7.0493E-05 | 2.0657E-05 |
| x^0 y^5 | 3.6989E-06 | -2.2677E-06 | 3.6989E-06 |  |  | 9.0283E-06 | 5.3756E-05 | 9.0283E-06 |
| x^6 y^0 | 7.7453E-08 | -9.1284E-07 | 7.7453E-08 |  |  | 4.5142E-06 | -6.7060E-06 | 4.5142E-06 |
| x^4 y^2 | -8.4114E-07 | -5.0035E-07 | -8.4114E-07 |  |  | 1.3405E-05 | 4.0670E-05 | 1.3405E-05 |
| x^2 y^4 | -1.0365E-06 | -1.4888E-06 | -1.0365E-06 |  |  | -3.5349E-06 | -1.2422E-05 | -3.5349E-06 |
| x^0 y^6 | -4.3165E-07 | -7.3623E-07 | -4.3165E-07 |  |  | -2.8475E-07 | -1.3515E-05 | -2.8475E-07 |
| x^6 y^1 | -1.3002E-06 | -6.3168E-07 | -1.3002E-06 |  |  | -5.1346E-07 | 3.1502E-06 | -5.1346E-07 |
| x^4 y^3 | 1.2342E-06 | -6.3965E-08 | 1.2342E-06 |  |  | -7.8525E-06 | -1.1946E-05 | -7.8525E-06 |
| x^2 y^5 | 1.4087E-07 | 1.2354E-09 | 1.4087E-07 |  |  | 1.4279E-06 | 2.4983E-06 | 1.4279E-06 |
| x^0 y^7 | -1.3709E-09 | -2.3532E-07 | -1.3709E-09 |  |  | 2.7125E-07 | 2.9738E-06 | 2.7125E-07 |
| x^8 y^0 | 8.7000E-08 | 1.7557E-08 | 8.7000E-08 |  |  | 1.0757E-07 | 2.0636E-07 | 1.0757E-07 |
| x^6 y^2 | 2.7905E-08 | -1.2032E-07 | 2.7905E-08 |  |  | -3.7044E-07 | -6.8609E-07 | -3.7044E-07 |
| x^4 y^4 | -2.3965E-07 | -1.8183E-07 | -2.3965E-07 |  |  | 1.4527E-06 | 1.6853E-06 | 1.4527E-06 |
| x^2 y^6 | -2.0211E-08 | -1.5204E-07 | -2.0211E-08 |  |  | -1.8478E-07 | -3.4509E-07 | -1.8478E-07 |
| x^0 y^8 | -8.2973E-10 | -7.6984E-08 | -8.2973E-10 |  |  | -2.8463E-08 | -2.8111E-07 | -2.8463E-08 |
| Z1 |  |  |  | 4.3990E-01 | 1.8375E+00 |  |  |  |
| Z3 |  |  |  | 1.2804E+00 | 1.2560E+00 |  |  |  |
| Z4 |  |  |  | -3.8088E-01 | 1.6337E+00 |  |  |  |
| Z5 |  |  |  | 5.0347E-01 | 5.3144E-01 |  |  |  |
| Z9 |  |  |  | -1.1152E-01 | 7.3174E-01 |  |  |  |
| Z10 |  |  |  | 5.6146E-01 | -7.1290E-01 |  |  |  |
| Z11 |  |  |  | 4.0343E-01 | -1.7417E+00 |  |  |  |
| Z12 |  |  |  | -3.3755E-01 | 5.7043E-01 |  |  |  |
| Z13 |  |  |  | 2.8137E-01 | 5.5825E-01 |  |  |  |
| Z19 |  |  |  | -2.8827E-01 | 1.9900E-01 |  |  |  |
| Z20 |  |  |  | 2.6649E-01 | -3.9167E-01 |  |  |  |
| Z21 |  |  |  | -1.9589E-01 | -1.2886E+00 |  |  |  |
| Z22 |  |  |  | -1.1702E-01 | -1.6970E+00 |  |  |  |
| Z23 |  |  |  | 8.9485E-02 | -1.2217E+00 |  |  |  |
| Z24 |  |  |  | -1.4055E-01 | 3.1918E-01 |  |  |  |
| Z25 |  |  |  | 1.2273E-01 | 2.0290E-01 |  |  |  |
| Z33 |  |  |  | -5.5987E-02 | 1.3053E-01 |  |  |  |
| Z34 |  |  |  | 1.6748E-02 | -1.3405E-01 |  |  |  |
| Z35 |  |  |  | 6.8211E-03 | -2.2998E-02 |  |  |  |
| Z36 |  |  |  | 1.5670E-01 | 6.1069E+00 |  |  |  |
| Z37 |  |  |  | 7.5871E-02 | 2.7587E+00 |  |  |  |
| Z38 |  |  |  | 1.7911E-03 | 2.5648E-01 |  |  |  |
| Z39 |  |  |  | -1.8299E-02 | -4.6007E-01 |  |  |  |
| Z40 |  |  |  | -2.2971E-02 | 1.2644E-01 |  |  |  |
| Z41 |  |  |  | 2.1558E-02 | -9.6945E-03 |  |  |  |
| Z51 |  |  |  | -3.6876E-03 | 3.9591E-03 |  |  |  |
| Z52 |  |  |  | 8.2867E-04 | 2.3508E-02 |  |  |  |
| Z53 |  |  |  | 1.9005E-02 | 8.0958E-02 |  |  |  |
| Z54 |  |  |  | 5.7853E-03 | 5.8805E-01 |  |  |  |
| Z55 |  |  |  | -2.7646E-02 | -2.0554E+00 |  |  |  |
| Z56 |  |  |  | 1.6117E-02 | -2.3005E-03 |  |  |  |
| Z57 |  |  |  | -8.9737E-03 | -1.1504E-01 |  |  |  |
| Z58 |  |  |  | 8.7488E-03 | 1.5088E-01 |  |  |  |
| Z59 |  |  |  | -2.4040E-03 | -5.1378E-02 |  |  |  |
| Z60 |  |  |  | -5.9937E-04 | 2.3046E-02 |  |  |  |
| Z61 |  |  |  | 1.1786E-03 | -1.0302E-02 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.2048 | 8.5942 | 0 | 0 | decenter first |
| 6 | 0 | 2.2048 | -8.5942 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -21.775 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21.775 | 0 | 0 | tilts first |
| 10 | 0 | -2.2048 | 8.5942 | 0 | 0 | decenter first |
| 12 | 0 | 2.2048 | -8.5942 | 0 | 0 | tilts first |
| 13 | 0 | -5.9749 | 57.593 | 0 | 0 | decenter first |
| 15 | 0 | 5.9749 | -57.593 | 0 | 0 | tilts first |
| 16 | 0 | -5.3875 | 65.056 | 0 | 0 | decenter first |
| 18 | 0 | 5.3875 | -65.056 | 0 | 0 | tilts first |
| 19 | 0 | -9.7960 | 6.0282 | 0 | 0 | decenter first |
| 21 | 0 | 9.7960 | -6.0282 | 0 | 0 | tilts first |
| 22 | 0 | -12.352 | -26.500 | 0 | 0 | decenter first |
| 24 | 0 | 12.352 | 26.500 | 0 | 0 | tilts first |
| 25 | 0 | -9.7960 | 6.0282 | 0 | 0 | decenter first |
| 27 | 0 | 9.7960 | -6.0282 | 0 | 0 | tilts first |
| 28 | 0 | -11.139 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in y of the chief ray over the tangent of the y field angle, for small angles | 17 | mm | 0.068 | printed | table 1 |
| cx | middle of the image: height of the chief ray of the field (0, 0) from the vertex of the last surface | field (0, 0) deg | 0 | mm | 0.01 | printed | table 8D |

## Printed but not compared

- Half of the image diagonal (2.822 mm) and half of the field angle (9.4 deg), table 1: they belong
  together only roughly, because the image is distorted.
- Plots of the sharpness (MTF) against the focus, and of the distortion: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The ray through the middle of the stop meets the image within 0.002 mm of its printed
  middle.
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
  is not in this file. Without it the light is sharpest 0.06 mm in front of the image plane, with an
  RMS blur below 0.001 mm. In the plane the blur is 0.008 mm. A thin plate of glass would move the
  sharpest point into the plane.
