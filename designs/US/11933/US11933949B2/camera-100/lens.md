# Folded phone camera with two prisms, 1 lens, 10 mm, f/2.0

- lens: US11933949B2/camera-100
- source: US11933949B2
- example: camera 100, tables 1, 2A, 2B, 2C, 2D, 2E, 2F, 2G, 2H, 21, 2J, 2K
- type: telephoto lens
- elements: 3
- surfaces: conic, asphere, freeform XY polynomial, freeform Zernike, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.0
- half_field_deg: 14.1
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
- Entrance pupil diameter 5.0000.
- Fields, field angle in deg as (x, y): (0, 0), (5.64, 4.23), (5.64, -4.23), (11.28, 8.46), (11.28,
  -8.46).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.10000 | air | stop |
| 2 | even asphere | 9.6851 | 0.68500 | 1.544 / 55.97 | L1R1 in the patent, element 1 |
| 3 | even asphere | -35.850 | 0.08806 | air | L1R2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.544 / 55.97 | P1S1 in the patent, element 2, prism 1 |
| 6 | coordinate break |  | 1.99584 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | P1S2 in the patent |
| 9 | coordinate break |  | -1.99584 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | P1S1 in the patent, the same face as surface 5, total reflection |
| 12 | coordinate break |  | 1.80244 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | Zernike | -5.4296 | 0 | air | P1S3 in the patent |
| 15 | coordinate break |  | -0.9692 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | Zernike | -5.6610 | 0 | 1.671 / 19.23 | P2S1 in the patent, element 3, prism 2 |
| 18 | coordinate break |  | 2.1244 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | P2S2 in the patent, total reflection |
| 21 | coordinate break |  | -0.9425 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | P2S3 in the patent |
| 24 | coordinate break |  | 0.9425 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | P2S2 in the patent, the same face as surface 20 |
| 27 | coordinate break |  | 1.2693 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.1081E-04 | -3.4319E-07 | -2.5887E-06 | 1.4052E-07 |
| 3 | 0 | -2.2926E-04 | 1.3412E-05 | -2.9379E-06 | 1.8324E-07 |

| term | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm |  |  |  | 3.0498 | 3.0498 |  |  |  |
| order |  |  |  | codev | codev |  |  |  |
| x^2 y^0 | 1.2328E-03 | 5.1746E-04 | 1.2328E-03 |  |  | 7.3128E-03 | 2.0725E-02 | 7.3128E-03 |
| x^0 y^2 | 4.3111E-03 | 3.5742E-03 | 4.3111E-03 |  |  | 1.3389E-02 | 3.8371E-02 | 1.3389E-02 |
| x^2 y^1 | 3.6478E-04 | 4.8065E-04 | 3.6478E-04 |  |  | -8.6068E-04 | -2.4160E-03 | -8.6068E-04 |
| x^0 y^3 | 3.6150E-04 | 9.8164E-04 | 3.6150E-04 |  |  | -7.0201E-04 | -2.6147E-03 | -7.0201E-04 |
| x^4 y^0 | 4.0324E-05 | 5.5470E-05 | 4.0324E-05 |  |  | 2.0413E-04 | 2.3937E-04 | 2.0413E-04 |
| x^2 y^2 | -1.9567E-05 | 6.2326E-05 | -1.9567E-05 |  |  | 4.4963E-05 | 4.3054E-04 | 4.4963E-05 |
| x^0 y^4 | -9.2506E-07 | 1.0288E-04 | -9.2506E-07 |  |  | -1.4962E-04 | -3.5917E-04 | -1.4962E-04 |
| x^4 y^1 | -2.5607E-05 | -1.4649E-05 | -2.5607E-05 |  |  | -2.9382E-05 | -1.9644E-04 | -2.9382E-05 |
| x^2 y^3 | -7.2075E-06 | -7.0812E-06 | -7.2075E-06 |  |  | -2.3458E-05 | -8.0213E-05 | -2.3458E-05 |
| x^0 y^5 | 3.5850E-06 | 1.3998E-05 | 3.5850E-06 |  |  | 2.4463E-05 | 1.3522E-04 | 2.4463E-05 |
| x^6 y^0 | 2.9916E-06 | 9.0699E-07 | 2.9916E-06 |  |  | 1.8794E-05 | 1.5783E-05 | 1.8794E-05 |
| x^4 y^2 | 6.1786E-07 | -4.8501E-06 | 6.1786E-07 |  |  | 5.9414E-06 | 4.8256E-05 | 5.9414E-06 |
| x^2 y^4 | -9.9562E-07 | -6.8238E-06 | -9.9562E-07 |  |  | 3.4009E-06 | -5.6418E-06 | 3.4009E-06 |
| x^0 y^6 | -1.1106E-07 | 1.3164E-06 | -1.1106E-07 |  |  | -8.9834E-07 | -1.3096E-05 | -8.9834E-07 |
| x^6 y^1 | 2.6702E-07 | 3.2005E-07 | 2.6702E-07 |  |  | -9.1301E-06 | -4.2369E-06 | -9.1301E-06 |
| x^4 y^3 | 3.4933E-07 | 5.9569E-07 | 3.4933E-07 |  |  | -1.7092E-06 | -8.9815E-06 | -1.7092E-06 |
| x^2 y^5 | -3.2195E-08 | -2.1128E-07 | -3.2195E-08 |  |  | -2.8930E-07 | 3.5679E-06 | -2.8930E-07 |
| x^0 y^7 | 2.9442E-08 | 4.7924E-07 | 2.9442E-08 |  |  | -1.8104E-09 | 5.1763E-08 | -1.8104E-09 |
| x^8 y^0 | -7.9587E-08 | 1.1881E-08 | -7.9587E-08 |  |  | 5.5755E-07 | -1.7716E-07 | 5.5755E-07 |
| x^6 y^2 | 6.5762E-08 | 6.1828E-07 | 6.5762E-08 |  |  | 3.6949E-07 | 2.3145E-07 | 3.6949E-07 |
| x^4 y^4 | -7.2555E-09 | 9.2337E-07 | -7.2555E-09 |  |  | 2.1167E-07 | 8.3435E-07 | 2.1167E-07 |
| x^2 y^6 | -6.3510E-08 | 1.5008E-07 | -6.3510E-08 |  |  | 1.7270E-08 | -4.9429E-07 | 1.7270E-08 |
| x^0 y^8 | -1.4553E-09 | 6.4118E-08 | -1.4553E-09 |  |  | 2.5066E-09 | -1.1385E-08 | 2.5066E-09 |
| Z1 |  |  |  | 1.1270E-01 | 1.0952E+00 |  |  |  |
| Z3 |  |  |  | 7.7990E-02 | 9.8386E-02 |  |  |  |
| Z4 |  |  |  | -2.3789E-02 | -2.7527E-02 |  |  |  |
| Z5 |  |  |  | -5.6901E-03 | 3.0773E-02 |  |  |  |
| Z9 |  |  |  | 6.1637E-03 | -1.8532E-02 |  |  |  |
| Z10 |  |  |  | 1.8562E-02 | 6.8280E-02 |  |  |  |
| Z11 |  |  |  | 3.1953E-03 | -1.0050E-02 |  |  |  |
| Z12 |  |  |  | 1.4158E-02 | 5.0446E-04 |  |  |  |
| Z13 |  |  |  | 1.9125E-02 | 1.3270E-02 |  |  |  |
| Z19 |  |  |  | 7.1611E-03 | -5.7044E-03 |  |  |  |
| Z20 |  |  |  | -1.8737E-03 | 3.1674E-03 |  |  |  |
| Z21 |  |  |  | 3.5065E-04 | 4.4215E-02 |  |  |  |
| Z22 |  |  |  | 1.1161E-03 | 3.3890E-02 |  |  |  |
| Z23 |  |  |  | 8.9128E-04 | -9.7978E-03 |  |  |  |
| Z24 |  |  |  | -2.4812E-03 | -7.5249E-03 |  |  |  |
| Z25 |  |  |  | -1.7085E-03 | 4.7831E-03 |  |  |  |
| Z33 |  |  |  | -1.1747E-04 | -4.6537E-03 |  |  |  |
| Z34 |  |  |  | -6.1182E-04 | -2.4610E-03 |  |  |  |
| Z35 |  |  |  | 2.1134E-04 | 7.2143E-03 |  |  |  |
| Z36 |  |  |  | -1.6513E-03 | -1.7016E-02 |  |  |  |
| Z37 |  |  |  | -4.6628E-04 | -6.4307E-03 |  |  |  |
| Z38 |  |  |  | 2.1694E-04 | 2.4255E-03 |  |  |  |
| Z39 |  |  |  | -3.6364E-04 | -2.5328E-04 |  |  |  |
| Z40 |  |  |  | 8.3883E-04 | -1.8655E-03 |  |  |  |
| Z41 |  |  |  | 2.7900E-04 | 1.5220E-03 |  |  |  |
| Z51 |  |  |  | 3.2965E-04 | -1.1014E-03 |  |  |  |
| Z52 |  |  |  | -1.9495E-04 | 1.2248E-03 |  |  |  |
| Z53 |  |  |  | 3.3374E-04 | 2.9369E-04 |  |  |  |
| Z54 |  |  |  | -1.6678E-04 | 1.5656E-04 |  |  |  |
| Z55 |  |  |  | 4.3056E-04 | 2.6684E-03 |  |  |  |
| Z56 |  |  |  | 1.6211E-04 | 5.3612E-04 |  |  |  |
| Z57 |  |  |  | -4.2780E-05 | 1.1697E-04 |  |  |  |
| Z58 |  |  |  | 4.7369E-05 | -1.1903E-04 |  |  |  |
| Z59 |  |  |  | -8.1842E-05 | 6.5491E-05 |  |  |  |
| Z60 |  |  |  | -7.9380E-05 | -4.2175E-04 |  |  |  |
| Z61 |  |  |  | -8.1680E-05 | 6.8164E-05 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.8716 | 7.4250 | 0 | 0 | decenter first |
| 6 | 0 | 1.8716 | -7.4250 | 0 | 0 | tilts first |
| 7 | 0 | 0 | -21.580 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21.580 | 0 | 0 | tilts first |
| 10 | 0 | -1.8716 | 7.4250 | 0 | 0 | decenter first |
| 12 | 0 | 1.8716 | -7.4250 | 0 | 0 | tilts first |
| 13 | 0 | -5.6451 | 57.031 | 0 | 0 | decenter first |
| 15 | 0 | 5.6451 | -57.031 | 0 | 0 | tilts first |
| 16 | 0 | -5.8661 | 64.858 | 0 | 0 | decenter first |
| 18 | 0 | 5.8661 | -64.858 | 0 | 0 | tilts first |
| 19 | 0 | -10.392 | 5.8192 | 0 | 0 | decenter first |
| 21 | 0 | 10.392 | -5.8192 | 0 | 0 | tilts first |
| 22 | 0 | -11.653 | -26.610 | 0 | 0 | decenter first |
| 24 | 0 | 11.653 | 26.610 | 0 | 0 | tilts first |
| 25 | 0 | -10.392 | 5.8192 | 0 | 0 | decenter first |
| 27 | 0 | 10.392 | -5.8192 | 0 | 0 | tilts first |
| 28 | 0 | -10.035 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in y of the chief ray over the tangent of the y field angle, for small angles | 10 | mm | 0.04 | printed | table 1 |
| cx | middle of the image: height of the chief ray of the field (0, 0) from the vertex of the last surface | field (0, 0) deg | 0 | mm | 0.01 | printed | table 2D |

## Printed but not compared

- Half of the image diagonal (2.52 mm) and half of the field angle (14.1 deg), table 1: they belong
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
  is not in this file. Without it the light is sharpest 0.17 mm in front of the image plane, with an
  RMS blur below 0.001 mm. In the plane the blur is 0.032 mm. A thin plate of glass would move the
  sharpest point into the plane.
