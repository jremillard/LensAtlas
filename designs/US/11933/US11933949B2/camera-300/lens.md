# Folded phone camera with two prisms, 1 lens, 15.3 mm, f/2.2

- lens: US11933949B2/camera-300
- source: US11933949B2
- example: camera 300, tables 1, 4A, 4B, 4C, 4D, 4E, 4F, 4G, 4H, 4I, 4J, 4K
- type: telephoto lens
- elements: 3
- surfaces: conic, asphere, freeform XY polynomial, freeform Zernike, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.3
- f_number: 2.2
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
- Entrance pupil diameter 6.9545.
- Fields, field angle in deg as (x, y): (0, 0), (3.76, 2.82), (3.76, -2.82), (7.52, 5.64), (7.52,
  -5.64).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.45000 | air | stop |
| 2 | even asphere | 13.779 | 1.0740 | 1.545 / 55.96 | L1R1 in the patent, element 1 |
| 3 | even asphere | -142.50 | 0.1437 | air | L1R2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.545 / 55.96 | P1S1 in the patent, element 2, prism 1 |
| 6 | coordinate break |  | 3.0502 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | P1S2 in the patent |
| 9 | coordinate break |  | -3.0502 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | P1S1 in the patent, the same face as surface 5, total reflection |
| 12 | coordinate break |  | 1.6417 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | -5.2022 | 0 | air | P1S3 in the patent |
| 15 | coordinate break |  | -0.7967 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -7.1912 | 0 | 1.640 / 23.52 | P2S1 in the patent, element 3, prism 2 |
| 18 | coordinate break |  | 2.3815 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | P2S2 in the patent, total reflection |
| 21 | coordinate break |  | -1.5528 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | P2S3 in the patent |
| 24 | coordinate break |  | 1.5528 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | P2S2 in the patent, the same face as surface 20 |
| 27 | coordinate break |  | 2.6559 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.9632E-05 | 3.4866E-06 | 3.7304E-07 |
| 3 | 0 | 8.3882E-07 | 8.5677E-06 | 2.4073E-07 |

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm |  |  |  | 5.0000 | 6.2500 |  |  |  |
| order |  |  |  | codev | codev |  |  |  |
| x^2 y^0 | -4.1030E-03 | -4.0517E-03 | -4.1030E-03 |  |  | -3.3900E-03 | -6.2694E-04 | -3.3900E-03 |
| x^0 y^2 | -2.0438E-03 | -6.4299E-03 | -2.0438E-03 |  |  | 1.2000E-02 | 3.1710E-02 | 1.2000E-02 |
| x^2 y^1 | 3.0841E-04 | 1.9527E-04 | 3.0841E-04 |  |  | -2.6583E-04 | -5.6440E-04 | -2.6583E-04 |
| x^0 y^3 | 2.1374E-04 | 1.9196E-04 | 2.1374E-04 |  |  | -8.9382E-05 | -1.1796E-03 | -8.9382E-05 |
| x^4 y^0 | 7.4688E-05 | 4.2377E-05 | 7.4688E-05 |  |  | 2.3106E-04 | 2.9229E-04 | 2.3106E-04 |
| x^2 y^2 | -5.8378E-05 | -3.5460E-05 | -5.8378E-05 |  |  | -1.7748E-04 | -2.3184E-04 | -1.7748E-04 |
| x^0 y^4 | -2.7081E-05 | -1.9359E-05 | -2.7081E-05 |  |  | -5.6288E-05 | -9.9880E-05 | -5.6288E-05 |
| x^4 y^1 | -8.1083E-06 | -3.1760E-06 | -8.1083E-06 |  |  | -7.6938E-05 | -1.3183E-04 | -7.6938E-05 |
| x^2 y^3 | 2.7833E-06 | -1.1339E-06 | 2.7833E-06 |  |  | 8.5945E-06 | 1.9399E-05 | 8.5945E-06 |
| x^0 y^5 | 1.3664E-06 | -6.9096E-07 | 1.3664E-06 |  |  | -8.7135E-07 | 2.9709E-05 | -8.7135E-07 |
| x^6 y^0 | 1.0048E-06 | -7.4827E-07 | 1.0048E-06 |  |  | 8.5941E-06 | 2.2939E-06 | 8.5941E-06 |
| x^4 y^2 | 8.0682E-07 | -2.1279E-06 | 8.0682E-07 |  |  | 1.8457E-05 | 3.5026E-05 | 1.8457E-05 |
| x^2 y^4 | -1.5666E-06 | -2.8271E-06 | -1.5666E-06 |  |  | 7.7362E-07 | -6.4207E-07 | 7.7362E-07 |
| x^0 y^6 | -2.3636E-07 | -7.7148E-07 | -2.3636E-07 |  |  | -5.2980E-07 | -8.7850E-06 | -5.2980E-07 |
| x^6 y^1 | -3.7678E-07 | -2.1208E-07 | -3.7678E-07 |  |  | -6.2832E-07 | 9.4914E-07 | -6.2832E-07 |
| x^4 y^3 | -7.0892E-08 | -4.6639E-08 | -7.0892E-08 |  |  | -3.3326E-06 | -6.9571E-06 | -3.3326E-06 |
| x^2 y^5 | 2.0387E-07 | -7.0024E-08 | 2.0387E-07 |  |  | 5.8876E-07 | 4.6764E-07 | 5.8876E-07 |
| x^0 y^7 | 5.3612E-09 | -6.0365E-08 | 5.3612E-09 |  |  | 4.1715E-07 | 2.1291E-06 | 4.1715E-07 |
| x^8 y^0 | 1.7177E-08 | 7.7508E-08 | 1.7177E-08 |  |  | -1.5106E-07 | -5.1533E-08 | -1.5106E-07 |
| x^6 y^2 | 9.2501E-09 | 2.2880E-07 | 9.2501E-09 |  |  | -2.2790E-07 | -4.2400E-07 | -2.2790E-07 |
| x^4 y^4 | 1.1531E-08 | 2.7047E-07 | 1.1531E-08 |  |  | 2.5596E-07 | 7.6908E-07 | 2.5596E-07 |
| x^2 y^6 | -1.0276E-08 | 1.3074E-07 | -1.0276E-08 |  |  | -1.0205E-07 | -1.0919E-07 | -1.0205E-07 |
| x^0 y^8 | -1.0023E-10 | 1.2554E-08 | -1.0023E-10 |  |  | -3.7415E-08 | -2.0390E-07 | -3.7415E-08 |
| Z1 |  |  |  | 4.3990E-01 | 1.8375E+00 |  |  |  |
| Z3 |  |  |  | 8.0953E-01 | 8.5303E-01 |  |  |  |
| Z4 |  |  |  | 6.3020E-02 | 1.0826E+00 |  |  |  |
| Z5 |  |  |  | 6.2129E-01 | 4.9466E-01 |  |  |  |
| Z9 |  |  |  | 2.2885E-01 | 7.5084E-01 |  |  |  |
| Z10 |  |  |  | 3.3807E-02 | -1.8544E+00 |  |  |  |
| Z11 |  |  |  | 1.1773E-01 | -9.6105E-01 |  |  |  |
| Z12 |  |  |  | 5.9172E-02 | 5.7025E-01 |  |  |  |
| Z13 |  |  |  | 2.3739E-01 | 4.4681E-01 |  |  |  |
| Z19 |  |  |  | 4.9033E-02 | 3.9429E-01 |  |  |  |
| Z20 |  |  |  | -2.7243E-02 | -1.1961E+00 |  |  |  |
| Z21 |  |  |  | -6.0975E-02 | 9.9587E-01 |  |  |  |
| Z22 |  |  |  | -3.4146E-02 | 3.1859E-01 |  |  |  |
| Z23 |  |  |  | 2.2046E-02 | -4.7837E-01 |  |  |  |
| Z24 |  |  |  | -7.1215E-05 | 2.9845E-01 |  |  |  |
| Z25 |  |  |  | 4.8177E-02 | 1.5519E-01 |  |  |  |
| Z33 |  |  |  | 1.5254E-02 | 9.9804E-02 |  |  |  |
| Z34 |  |  |  | -2.2465E-02 | -3.2426E-01 |  |  |  |
| Z35 |  |  |  | 3.4118E-03 | 2.0437E-01 |  |  |  |
| Z36 |  |  |  | 2.9765E-03 | -7.8131E-02 |  |  |  |
| Z37 |  |  |  | 4.3637E-04 | 4.5649E-02 |  |  |  |
| Z38 |  |  |  | -4.5495E-03 | 4.3533E-03 |  |  |  |
| Z39 |  |  |  | -5.7368E-03 | -8.8371E-02 |  |  |  |
| Z40 |  |  |  | 8.2263E-03 | 6.1961E-02 |  |  |  |
| Z41 |  |  |  | 1.1196E-02 | 4.4628E-02 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.8639 | 8.2147 | 0 | 0 | decenter first |
| 6 | 0 | 2.8639 | -8.2147 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -21.598 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21.598 | 0 | 0 | tilts first |
| 10 | 0 | -2.8639 | 8.2147 | 0 | 0 | decenter first |
| 12 | 0 | 2.8639 | -8.2147 | 0 | 0 | tilts first |
| 13 | 0 | -7.5501 | 57.781 | 0 | 0 | decenter first |
| 15 | 0 | 7.5501 | -57.781 | 0 | 0 | tilts first |
| 16 | 0 | -6.8198 | 65.363 | 0 | 0 | decenter first |
| 18 | 0 | 6.8198 | -65.363 | 0 | 0 | tilts first |
| 19 | 0 | -12.013 | 6.1548 | 0 | 0 | decenter first |
| 21 | 0 | 12.013 | -6.1548 | 0 | 0 | tilts first |
| 22 | 0 | -14.077 | -26.527 | 0 | 0 | decenter first |
| 24 | 0 | 14.077 | 26.527 | 0 | 0 | tilts first |
| 25 | 0 | -12.013 | 6.1548 | 0 | 0 | decenter first |
| 27 | 0 | 12.013 | -6.1548 | 0 | 0 | tilts first |
| 28 | 0 | -12.623 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in y of the chief ray over the tangent of the y field angle, for small angles | 15.3 | mm | 0.061 | printed | table 1 |
| cx | middle of the image: height of the chief ray of the field (0, 0) from the vertex of the last surface | field (0, 0) deg | 0 | mm | 0.01 | printed | table 4D |

## Printed but not compared

- Half of the image diagonal (2.52 mm) and half of the field angle (9.4 deg), table 1: they belong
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
  is not in this file. Without it the light is sharpest 0.08 mm in front of the image plane, with an
  RMS blur below 0.001 mm. In the plane the blur is 0.014 mm. A thin plate of glass would move the
  sharpest point into the plane.
