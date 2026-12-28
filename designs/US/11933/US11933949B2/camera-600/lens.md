# Folded phone camera with two prisms, 1 lens, 30.6 mm, f/4.0

- lens: US11933949B2/camera-600
- source: US11933949B2
- example: camera 600, tables 1, 7A, 7B, 7C, 7D, 7E, 7F, 7G, 7H, 7I, 7J, 7K
- type: telephoto lens
- elements: 3
- surfaces: conic, asphere, freeform XY polynomial, freeform Zernike, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.6
- f_number: 4.0
- half_field_deg: 4.7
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
- Fields, field angle in deg as (x, y): (0, 0), (1.88, 1.41), (1.88, -1.41), (3.76, 2.82), (3.76,
  -2.82).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop |
| 2 | even asphere | 9.2029 | 1.2180 | 1.544 / 55.97 | L1R1 in the patent, element 1 |
| 3 | even asphere | 15.192 | 0.7699 | air | L1R2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.544 / 55.97 | P1S1 in the patent, element 2, prism 1 |
| 6 | coordinate break |  | 3.1334 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | P1S2 in the patent |
| 9 | coordinate break |  | -3.1334 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | P1S1 in the patent, the same face as surface 5, total reflection |
| 12 | coordinate break |  | 2.7850 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | -8.6358 | 0 | air | P1S3 in the patent |
| 15 | coordinate break |  | -2.8943 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -7.1904 | 0 | 1.671 / 19.23 | P2S1 in the patent, element 3, prism 2 |
| 18 | coordinate break |  | 3.1927 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | P2S2 in the patent, total reflection |
| 21 | coordinate break |  | -2.4191 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | P2S3 in the patent |
| 24 | coordinate break |  | 2.4191 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | P2S2 in the patent, the same face as surface 20 |
| 27 | coordinate break |  | 2.4287 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.0982E-04 | 2.7779E-06 | 1.4634E-07 |
| 3 | 0 | 2.4752E-04 | 4.9210E-06 | 1.6847E-07 |

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm |  |  |  | 10.000 | 12.500 |  |  |  |
| order |  |  |  | codev | codev |  |  |  |
| x^2 y^0 | -8.2779E-04 | -9.0426E-03 | -8.2779E-04 |  |  | 1.4914E-02 | -9.8263E-03 | 1.4914E-02 |
| x^0 y^2 | -5.9148E-03 | -1.4448E-02 | -5.9148E-03 |  |  | 1.3470E-02 | 2.5527E-02 | 1.3470E-02 |
| x^2 y^1 | -2.4660E-04 | -2.4112E-05 | -2.4660E-04 |  |  | -3.8041E-03 | -3.3991E-03 | -3.8041E-03 |
| x^0 y^3 | 5.5736E-04 | 2.6340E-04 | 5.5736E-04 |  |  | 1.1921E-03 | 3.0296E-04 | 1.1921E-03 |
| x^4 y^0 | -1.1282E-06 | -9.0849E-06 | -1.1282E-06 |  |  | 2.0673E-04 | 1.0784E-04 | 2.0673E-04 |
| x^2 y^2 | -8.4651E-06 | -3.4202E-05 | -8.4651E-06 |  |  | -7.3145E-05 | 1.1260E-04 | -7.3145E-05 |
| x^0 y^4 | -5.7940E-05 | -1.5518E-05 | -5.7940E-05 |  |  | 5.6914E-05 | -5.1418E-05 | 5.6914E-05 |
| x^4 y^1 | 6.0643E-06 | 4.5692E-07 | 6.0643E-06 |  |  | -3.1082E-05 | 3.3765E-05 | -3.1082E-05 |
| x^2 y^3 | 4.2961E-06 | -4.4335E-07 | 4.2961E-06 |  |  | 6.5040E-05 | 2.6094E-05 | 6.5040E-05 |
| x^0 y^5 | 4.5389E-06 | -8.4713E-07 | 4.5389E-06 |  |  | -7.3318E-06 | 2.3030E-06 | -7.3318E-06 |
| x^6 y^0 | -4.9393E-07 | -3.5078E-07 | -4.9393E-07 |  |  | -1.4514E-06 | -6.0219E-06 | -1.4514E-06 |
| x^4 y^2 | -9.2749E-07 | -5.7510E-07 | -9.2749E-07 |  |  | 1.1472E-06 | -3.1429E-06 | 1.1472E-06 |
| x^2 y^4 | -4.6152E-07 | -3.8514E-07 | -4.6152E-07 |  |  | -4.5996E-06 | -4.8442E-06 | -4.5996E-06 |
| x^0 y^6 | -2.0114E-07 | -1.5611E-07 | -2.0114E-07 |  |  | -3.2421E-07 | -2.0877E-07 | -3.2421E-07 |
| Z1 |  |  |  | 2.2487E+00 | 3.6301E+00 |  |  |  |
| Z3 |  |  |  | 2.0577E+00 | 4.0054E+00 |  |  |  |
| Z4 |  |  |  | 3.1844E+00 | 2.1121E+00 |  |  |  |
| Z5 |  |  |  | 2.7106E+00 | 4.3072E-01 |  |  |  |
| Z9 |  |  |  | -5.7599E-01 | 1.0196E+00 |  |  |  |
| Z10 |  |  |  | -1.7279E+00 | 2.3775E+00 |  |  |  |
| Z11 |  |  |  | 1.3733E-01 | 5.3816E+00 |  |  |  |
| Z12 |  |  |  | 1.1627E+00 | 5.9378E-01 |  |  |  |
| Z13 |  |  |  | -1.8046E-01 | 4.7426E-01 |  |  |  |
| Z19 |  |  |  | -3.1012E-01 | 9.4246E-01 |  |  |  |
| Z20 |  |  |  | -2.0870E+00 | -1.8285E+00 |  |  |  |
| Z21 |  |  |  | -9.0824E-01 | -5.4785E+01 |  |  |  |
| Z22 |  |  |  | 2.7265E+00 | -6.4703E+01 |  |  |  |
| Z23 |  |  |  | 1.7344E+00 | 5.9021E+00 |  |  |  |
| Z24 |  |  |  | 3.7931E-01 | 5.3321E-01 |  |  |  |
| Z25 |  |  |  | -2.7709E-01 | 2.3571E-01 |  |  |  |
| Z33 |  |  |  | -1.5751E-01 | 6.5779E-01 |  |  |  |
| Z34 |  |  |  | -5.7027E-01 | -7.1924E-01 |  |  |  |
| Z35 |  |  |  | 7.1266E-01 | -8.9669E+00 |  |  |  |
| Z36 |  |  |  | 9.7281E-01 | 1.8550E+01 |  |  |  |
| Z37 |  |  |  | -1.6562E-01 | 9.4747E+00 |  |  |  |
| Z38 |  |  |  | -2.2530E-02 | -1.1673E+01 |  |  |  |
| Z39 |  |  |  | 2.3460E-01 | 2.2152E+00 |  |  |  |
| Z40 |  |  |  | 1.6191E-01 | -2.6436E-01 |  |  |  |
| Z41 |  |  |  | -1.2848E-01 | -6.3642E-02 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.9889 | 8.8143 | 0 | 0 | decenter first |
| 6 | 0 | 2.9889 | -8.8143 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -21.824 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21.824 | 0 | 0 | tilts first |
| 10 | 0 | -2.9889 | 8.8143 | 0 | 0 | decenter first |
| 12 | 0 | 2.9889 | -8.8143 | 0 | 0 | tilts first |
| 13 | 0 | -6.9575 | 57.860 | 0 | 0 | decenter first |
| 15 | 0 | 6.9575 | -57.860 | 0 | 0 | tilts first |
| 16 | 0 | -6.3392 | 64.345 | 0 | 0 | decenter first |
| 18 | 0 | 6.3392 | -64.345 | 0 | 0 | tilts first |
| 19 | 0 | -12.987 | 5.7788 | 0 | 0 | decenter first |
| 21 | 0 | 12.987 | -5.7788 | 0 | 0 | tilts first |
| 22 | 0 | -16.172 | -26.394 | 0 | 0 | decenter first |
| 24 | 0 | 16.172 | 26.394 | 0 | 0 | tilts first |
| 25 | 0 | -12.987 | 5.7788 | 0 | 0 | decenter first |
| 27 | 0 | 12.987 | -5.7788 | 0 | 0 | tilts first |
| 28 | 0 | -13.080 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in y of the chief ray over the tangent of the y field angle, for small angles | 30.6 | mm | 0.12 | printed | table 1 |
| cx | middle of the image: height of the chief ray of the field (0, 0) from the vertex of the last surface | field (0, 0) deg | 0 | mm | 0.01 | printed | table 7D |

## Printed but not compared

- Half of the image diagonal (2.52 mm) and half of the field angle (4.7 deg), table 1: they belong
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
  is not in this file. Without it the light is sharpest 0.07 mm in front of the image plane, with an
  RMS blur below 0.001 mm. In the plane the blur is 0.006 mm. A thin plate of glass would move the
  sharpest point into the plane.
