# Folded phone camera with two prisms, 1 lens, 24.48 mm, f/3.2

- lens: US11933949B2/camera-500
- source: US11933949B2
- example: camera 500, tables 1, 6A, 6B, 6C, 6D, 6E, 6F, 6G, 6H, 6I, 6J, 6K
- type: telephoto lens
- elements: 3
- surfaces: conic, asphere, freeform XY polynomial, freeform Zernike, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 3.2
- half_field_deg: 5.9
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
- Entrance pupil diameter 7.6500.
- Fields, field angle in deg as (x, y): (0, 0), (2.36, 1.77), (2.36, -1.77), (4.72, 3.54), (4.72,
  -3.54).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop |
| 2 | even asphere | 11.108 | 0.91331 | 1.544 / 55.97 | L1R1 in the patent, element 1 |
| 3 | even asphere | 49.615 | 0.74819 | air | L1R2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.544 / 55.97 | P1S1 in the patent, element 2, prism 1 |
| 6 | coordinate break |  | 2.9037 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | P1S2 in the patent |
| 9 | coordinate break |  | -2.9037 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | P1S1 in the patent, the same face as surface 5, total reflection |
| 12 | coordinate break |  | 1.7304 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | -7.0171 | 0 | air | P1S3 in the patent |
| 15 | coordinate break |  | -1.5730 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -6.7659 | 0 | 1.671 / 19.23 | P2S1 in the patent, element 3, prism 2 |
| 18 | coordinate break |  | 2.9079 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | P2S2 in the patent, total reflection |
| 21 | coordinate break |  | -2.4154 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | P2S3 in the patent |
| 24 | coordinate break |  | 2.4154 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | P2S2 in the patent, the same face as surface 20 |
| 27 | coordinate break |  | 2.2732 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.8523E-05 | -3.1053E-07 | 3.6348E-08 |
| 3 | 0 | -2.3386E-05 | 1.5326E-06 | 4.0305E-08 |

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm |  |  |  | 8.0000 | 10.000 |  |  |  |
| order |  |  |  | codev | codev |  |  |  |
| x^2 y^0 | -1.2574E-03 | -5.3713E-03 | -1.2574E-03 |  |  | 5.8481E-03 | -6.7780E-03 | 5.8481E-03 |
| x^0 y^2 | -3.4899E-03 | -9.7583E-03 | -3.4899E-03 |  |  | 1.4979E-02 | 2.7419E-02 | 1.4979E-02 |
| x^2 y^1 | -9.3471E-05 | 6.8529E-05 | -9.3471E-05 |  |  | -2.2908E-03 | -2.5576E-03 | -2.2908E-03 |
| x^0 y^3 | 3.0175E-04 | 2.0767E-04 | 3.0175E-04 |  |  | 9.9992E-04 | -6.2003E-05 | 9.9992E-04 |
| x^4 y^0 | 1.0196E-05 | 1.8023E-06 | 1.0196E-05 |  |  | 1.7355E-04 | 1.3028E-04 | 1.7355E-04 |
| x^2 y^2 | -8.4511E-06 | -2.5461E-05 | -8.4511E-06 |  |  | 6.6700E-05 | 2.1446E-04 | 6.6700E-05 |
| x^0 y^4 | -3.1020E-05 | -1.2655E-05 | -3.1020E-05 |  |  | -6.3692E-05 | -1.2590E-04 | -6.3692E-05 |
| x^4 y^1 | 4.5054E-06 | 3.3642E-07 | 4.5054E-06 |  |  | -3.3311E-05 | -3.9522E-06 | -3.3311E-05 |
| x^2 y^3 | 2.4496E-06 | -5.2884E-07 | 2.4496E-06 |  |  | 1.0893E-05 | -2.7222E-05 | 1.0893E-05 |
| x^0 y^5 | 2.1977E-06 | -9.4009E-07 | 2.1977E-06 |  |  | -1.8513E-05 | 3.1668E-06 | -1.8513E-05 |
| x^6 y^0 | -3.1450E-07 | -4.9775E-07 | -3.1450E-07 |  |  | -3.0405E-07 | -4.5754E-06 | -3.0405E-07 |
| x^4 y^2 | -7.6725E-07 | -1.0824E-06 | -7.6725E-07 |  |  | 2.0500E-06 | -2.0350E-06 | 2.0500E-06 |
| x^2 y^4 | -2.7463E-07 | -7.5822E-07 | -2.7463E-07 |  |  | -1.6597E-06 | 2.0963E-07 | -1.6597E-06 |
| x^0 y^6 | -9.2808E-08 | -2.2155E-07 | -9.2808E-08 |  |  | 9.5906E-07 | 1.1836E-07 | 9.5906E-07 |
| Z1 |  |  |  | 6.2089E-01 | 2.7976E+00 |  |  |  |
| Z3 |  |  |  | 1.2815E+00 | 2.7250E+00 |  |  |  |
| Z4 |  |  |  | 2.3659E+00 | 3.1104E+00 |  |  |  |
| Z5 |  |  |  | 1.0846E+00 | 2.4097E-01 |  |  |  |
| Z9 |  |  |  | -3.0334E-01 | 8.4945E-01 |  |  |  |
| Z10 |  |  |  | -7.3919E-01 | 6.9713E-01 |  |  |  |
| Z11 |  |  |  | -7.6865E-01 | 1.5345E+01 |  |  |  |
| Z12 |  |  |  | 1.3237E+00 | 4.3060E-01 |  |  |  |
| Z13 |  |  |  | -2.7353E-01 | 4.8787E-01 |  |  |  |
| Z19 |  |  |  | -3.3278E-01 | 6.4501E-01 |  |  |  |
| Z20 |  |  |  | -2.4673E-01 | -1.8877E+00 |  |  |  |
| Z21 |  |  |  | 7.5606E-01 | -1.0193E+00 |  |  |  |
| Z22 |  |  |  | 1.0313E-01 | -1.2919E+01 |  |  |  |
| Z23 |  |  |  | -1.8634E-01 | 5.1161E+00 |  |  |  |
| Z24 |  |  |  | 4.3999E-01 | 1.4155E-01 |  |  |  |
| Z25 |  |  |  | -1.4850E-01 | 2.5003E-01 |  |  |  |
| Z33 |  |  |  | -6.7682E-02 | 5.1597E-01 |  |  |  |
| Z34 |  |  |  | -8.6103E-02 | -9.6561E-01 |  |  |  |
| Z35 |  |  |  | 1.9254E-01 | 7.9243E-01 |  |  |  |
| Z36 |  |  |  | -5.3608E-02 | 2.7432E+00 |  |  |  |
| Z37 |  |  |  | 5.8097E-02 | 3.9039E+00 |  |  |  |
| Z38 |  |  |  | 2.5860E-02 | -1.7259E+00 |  |  |  |
| Z39 |  |  |  | -5.0847E-02 | 8.6447E-01 |  |  |  |
| Z40 |  |  |  | 7.0788E-02 | -8.7006E-02 |  |  |  |
| Z41 |  |  |  | -3.9819E-02 | -7.5066E-04 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.7510 | 8.3182 | 0 | 0 | decenter first |
| 6 | 0 | 2.7510 | -8.3182 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -21.726 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21.726 | 0 | 0 | tilts first |
| 10 | 0 | -2.7510 | 8.3182 | 0 | 0 | decenter first |
| 12 | 0 | 2.7510 | -8.3182 | 0 | 0 | tilts first |
| 13 | 0 | -7.2396 | 57.051 | 0 | 0 | decenter first |
| 15 | 0 | 7.2396 | -57.051 | 0 | 0 | tilts first |
| 16 | 0 | -6.2521 | 64.657 | 0 | 0 | decenter first |
| 18 | 0 | 6.2521 | -64.657 | 0 | 0 | tilts first |
| 19 | 0 | -12.392 | 5.9020 | 0 | 0 | decenter first |
| 21 | 0 | 12.392 | -5.9020 | 0 | 0 | tilts first |
| 22 | 0 | -15.580 | -26.427 | 0 | 0 | decenter first |
| 24 | 0 | 15.580 | 26.427 | 0 | 0 | tilts first |
| 25 | 0 | -12.392 | 5.9020 | 0 | 0 | decenter first |
| 27 | 0 | 12.392 | -5.9020 | 0 | 0 | tilts first |
| 28 | 0 | -13.011 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in y of the chief ray over the tangent of the y field angle, for small angles | 24.48 | mm | 0.098 | printed | table 1 |
| cx | middle of the image: height of the chief ray of the field (0, 0) from the vertex of the last surface | field (0, 0) deg | 0 | mm | 0.01 | printed | table 6D |

## Printed but not compared

- Half of the image diagonal (2.52 mm) and half of the field angle (5.9 deg), table 1: they belong
  together only roughly, because the image is distorted.
- Plots of the sharpness (MTF) against the focus, and of the distortion: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The ray through the middle of the stop meets the image within 0.002 mm of its printed
  middle.
- Corrected: the patent prints the tilts of P1S2 as -2.1726E-01, P1S3 as 5.7051E-01, P2S1 as
  6.4657E-01, P2S3 as -2.6427E-01. The other cameras of the patent have angles of 20 to 70 degrees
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
  is not in this file. Without it the light is sharpest 0.07 mm in front of the image plane, with an
  RMS blur below 0.001 mm. In the plane the blur is 0.008 mm. A thin plate of glass would move the
  sharpest point into the plane.
