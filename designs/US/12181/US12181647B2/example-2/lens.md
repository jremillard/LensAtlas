# Zoom lens with two sliding freeform lenses, 15 elements, 4.6 to 83 mm, f/2.1 to f/3.9

- lens: US12181647B2/example-2
- source: US12181647B2
- example: example 2, tables 6 to 10
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6320, 19.6154, 82.9531
- f_number: 2.0615, 3.7187, 3.9108
- half_field_deg: 1.4 to 37.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a range of 18 times for video cameras by Sony, from the patent "Variable focal
distance lens system and imaging device". Two thin freeform lenses near the stop, XY polynomials up
to order 9, slide in opposite directions across the axis and change their power. Three other groups
move along the axis. The printed focal lengths in x and y test the freeform terms.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 21, diameter 8.2956 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (33.89, 20.70), (33.89, -20.70).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 39, plane.

| position | focal length in y (mm) | F-number in y | d5 | d12 | d21 | d26 | d28 | d30 | y13 | y17 | stop diameter |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6320 | 2.0615 | 0.8456 | 21.6599 | 8.0546 | 2.5980 | 2.8970 | 3.5107 | 7.6169 | -7.4254 | 8.2956 |
| 2 | 19.6154 | 3.7187 | 12.8695 | 9.6359 | 2.7000 | 2.5238 | 5.5870 | 6.2495 | 0.1385 | -0.0710 | 6.5224 |
| 3 | 82.9531 | 3.9108 | 21.5054 | 1.0000 | 2.7000 | 1.6925 | 4.1503 | 8.5175 | -9.3763 | 9.3562 | 6.3802 |

The spaces d and the shifts y change with the zoom. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 45.8928 | 1.0000 | 1.94577 / 18.01 |  |
| 2 | sphere | 28.1837 | 3.9614 | 1.55903 / 73.64 |  |
| 3 | sphere | 573.4217 | 0.1500 | air |  |
| 4 | sphere | 25.0000 | 3.0666 | 1.88100 / 40.14 |  |
| 5 | sphere | 67.1334 | d5 | air |  |
| 6 | even asphere | 1542.0345 | 0.5000 | 1.88202 / 37.22 |  |
| 7 | even asphere | 11.8900 | 3.1985 | air |  |
| 8 | sphere | -15.2497 | 0.4000 | 1.88100 / 40.14 |  |
| 9 | sphere | 21.7204 | 2.1988 | 1.94595 / 17.98 |  |
| 10 | sphere | -20.7626 | 0.4000 | air |  |
| 11 | sphere | -16.0910 | 0.4000 | 1.88087 / 40.15 |  |
| 12 | sphere | 150.0000 | d12 | air |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | -38.2450 | 0.6400 | 1.63423 / 23.87 | freeform lens A, surface 13 in the patent |
| 15 | XY polynomial | -43.6888 | 0 | air | freeform lens A, surface 14 in the patent |
| 16 | coordinate break |  | 0.4100 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | -38.2450 | 0.6400 | 1.52470 / 56.236 | freeform lens B, surface 15 in the patent |
| 19 | XY polynomial | -43.6888 | 0 | air | freeform lens B, surface 16 in the patent |
| 20 | coordinate break |  | 0.5500 |  |  |
| 21 | sphere | infinity | d21 | air | stop, surface 17 in the patent |
| 22 | even asphere | 13.4000 | 3.0380 | 1.61879 / 63.86 | surface 18 in the patent |
| 23 | even asphere | -64.1442 | 0.2000 | air | surface 19 in the patent |
| 24 | sphere | 14.0000 | 2.4043 | 1.61579 / 64.41 | surface 20 in the patent |
| 25 | sphere | 51.7485 | 0.5000 | 1.93078 / 22.68 | surface 21 in the patent |
| 26 | sphere | 16.6000 | d26 | air | surface 22 in the patent |
| 27 | even asphere | 14.0895 | 2.5834 | 1.51738 / 77.45 | surface 23 in the patent |
| 28 | even asphere | -24.5082 | d28 | air | surface 24 in the patent |
| 29 | even asphere | -45.1067 | 0.4000 | 1.83066 / 40.80 | surface 25 in the patent |
| 30 | even asphere | 9.2600 | d30 | air | surface 26 in the patent |
| 31 | even asphere | 47.9867 | 2.3508 | 1.61881 / 63.86 | surface 27 in the patent |
| 32 | even asphere | -10.6736 | 1.0500 | air | surface 28 in the patent |
| 33 | sphere | infinity | 0.3000 | 1.51680 / 64.20 | filter or cover glass, surface 29 in the patent |
| 34 | sphere | infinity | 1.7500 | air | filter or cover glass, surface 30 in the patent |
| 35 | sphere | infinity | 0.7500 | 1.51680 / 64.20 | filter or cover glass, surface 31 in the patent |
| 36 | sphere | infinity | 0.7000 | air | filter or cover glass, surface 32 in the patent |
| 37 | sphere | infinity | 0.5000 | 1.51680 / 64.20 | filter or cover glass, surface 33 in the patent |
| 38 | sphere | infinity | 0.8000 | air | filter or cover glass, surface 34 in the patent |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0.710992E-03 | -0.249156E-04 | 0.435303E-06 | -0.279130E-08 |
| 7 | 0 | 0.739912E-03 | -0.128934E-04 | -0.213179E-06 | 0.113485E-07 |
| 22 | 0 | -0.365249E-04 | 0.114928E-05 | -0.313616E-07 | 0 |
| 23 | 0 | 0.106517E-04 | 0.188755E-05 | -0.489390E-07 | 0 |
| 27 | 0 | -0.145339E-03 | 0.347096E-05 | -0.100498E-06 | 0 |
| 28 | 0 | 0.140305E-03 | 0.244437E-05 | -0.518938E-07 | 0 |
| 29 | 0 | -0.248457E-03 | 0.816196E-05 | 0.277077E-07 | 0 |
| 30 | 0 | -0.154273E-03 | 0.670139E-05 | 0.108127E-06 | 0 |
| 31 | 0 | 0.279092E-03 | -0.178969E-04 | 0.595191E-06 | -0.104307E-07 |
| 32 | 0 | 0.551530E-03 | -0.241402E-04 | 0.704662E-06 | -0.105780E-07 |

| term | surface 14 | surface 15 | surface 18 | surface 19 |
|---|---|---|---|---|
| K | -9.6964E+00 | -2.0214E+00 | -9.6964E+00 | -2.0214E+00 |
| x^0 y^1 | -1.5755E-02 | -1.5624E-02 | 1.5755E-02 | 1.5624E-02 |
| x^2 y^0 | 9.8874E-03 | 8.3855E-03 | 9.8874E-03 | 8.3855E-03 |
| x^0 y^2 | 9.3393E-03 | 7.8790E-03 | 9.3393E-03 | 7.8790E-03 |
| x^2 y^1 | 2.8927E-04 | 3.4092E-04 | -2.8927E-04 | -3.4092E-04 |
| x^0 y^3 | -1.0644E-05 | 1.0962E-05 | 1.0644E-05 | -1.0962E-05 |
| x^4 y^0 | 9.2507E-05 | 1.0596E-04 | 9.2507E-05 | 1.0596E-04 |
| x^2 y^2 | 1.7017E-04 | 1.9924E-04 | 1.7017E-04 | 1.9924E-04 |
| x^0 y^4 | 3.2879E-05 | 4.8965E-05 | 3.2879E-05 | 4.8965E-05 |
| x^4 y^1 | 8.7129E-06 | 6.8877E-06 | -8.7129E-06 | -6.8877E-06 |
| x^2 y^3 | -8.4676E-06 | -9.8044E-06 | 8.4676E-06 | 9.8044E-06 |
| x^0 y^5 | -3.9227E-07 | -5.6958E-07 | 3.9227E-07 | 5.6958E-07 |
| x^6 y^0 | -1.2083E-06 | -1.2381E-06 | -1.2083E-06 | -1.2381E-06 |
| x^4 y^2 | -4.7483E-06 | -4.8176E-06 | -4.7483E-06 | -4.8176E-06 |
| x^2 y^4 | -2.8030E-07 | -5.0992E-07 | -2.8030E-07 | -5.0992E-07 |
| x^0 y^6 | -8.2982E-08 | -1.3431E-07 | -8.2982E-08 | -1.3431E-07 |
| x^6 y^1 | -2.7267E-07 | -2.4723E-07 | 2.7267E-07 | 2.4723E-07 |
| x^4 y^3 | -1.0783E-07 | -6.5507E-08 | 1.0783E-07 | 6.5507E-08 |
| x^2 y^5 | 1.5253E-07 | 1.5786E-07 | -1.5253E-07 | -1.5786E-07 |
| x^0 y^7 | 1.1277E-08 | 1.1689E-08 | -1.1277E-08 | -1.1669E-08 |
| x^6 y^2 | 3.4760E-08 | 3.3126E-08 | 3.4760E-08 | 3.3126E-08 |
| x^4 y^4 | 1.5293E-09 | 3.7097E-09 | 1.5293E-09 | 3.7097E-09 |
| x^2 y^6 | -5.4032E-09 | -4.3562E-09 | -5.4032E-09 | -4.3562E-09 |
| x^0 y^8 | -2.3373E-10 | -1.2212E-10 | -2.3373E-10 | -1.2212E-10 |
| x^8 y^1 | -1.1343E-08 | -1.1007E-08 | 1.1343E-08 | 1.1007E-08 |
| x^6 y^3 | 6.1491E-09 | 5.3934E-09 | -6.1491E-09 | -5.3934E-09 |
| x^4 y^5 | -1.2596E-09 | -1.3672E-09 | 1.2596E-09 | 1.3672E-09 |
| x^2 y^7 | -7.0213E-10 | -6.9932E-10 | 7.0213E-10 | 6.9932E-10 |
| x^0 y^9 | -4.1720E-11 | -4.1736E-11 | 4.1720E-11 | 4.1736E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 13 | 0 | y13 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -y13 | 0 | 0 | 0 | decenter first |
| 17 | 0 | y17 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -y17 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx1 | focal length in x | position 1 | 4.6320 | mm | 0.0232 | printed | table 7 |
| fx2 | focal length in x | position 2 | 19.6243 | mm | 0.0981 | printed | table 7 |
| fx3 | focal length in x | position 3 | 83.0361 | mm | 0.415 | printed | table 7 |
| fy1 | focal length in y | position 1 | 4.6320 | mm | 0.0232 | printed | table 7 |
| fy2 | focal length in y | position 2 | 19.6154 | mm | 0.0981 | printed | table 7 |
| fy3 | focal length in y | position 3 | 82.9531 | mm | 0.415 | printed | table 7 |
| Fx1 | F-number in x | position 1 | 2.0615 |  | 0.041 | printed | table 7 |
| Fx2 | F-number in x | position 2 | 3.7204 |  | 0.074 | printed | table 7 |
| Fx3 | F-number in x | position 3 | 3.9147 |  | 0.078 | printed | table 7 |
| Fy1 | F-number in y | position 1 | 2.0615 |  | 0.041 | printed | table 7 |
| Fy2 | F-number in y | position 2 | 3.7187 |  | 0.074 | printed | table 7 |
| Fy3 | F-number in y | position 3 | 3.9108 |  | 0.078 | printed | table 7 |

## Printed but not compared

- Values of the conditional expressions; distortion grids; spot diagrams. See [text.md](../text.md)
  and the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. It gives the printed focal lengths in all three positions within 0.3%, and the F-numbers
  within about 1% with the stop described below.
- The fields above belong to position 1. In position 3 the figure with the spots has (2.145, 1.206)
  and (2.145, -1.206).
- Corrected: the patent prints the size of the stop, 4.1478, 3.2612, 3.1901, as "diaphragm
  diameter", but only with twice this size does the lens have the printed F-numbers. So the printed
  number is the radius. In example 3 the printed number is the diameter.
- The second freeform lens is the first one turned by 180 deg about the axis, so each coefficient is
  printed twice, with the sign of the odd powers of y reversed. This shows most misprints.
- Corrected in the freeform terms, with the other lens as proof: y of surface 14 is -1.5624E-02
  (printed -15624E-02); x^2 of surface 15 is 9.8874E-03 (printed 9.8574E-03); x^4 y^4 of surface 15
  is 1.5293E-09 (printed 1.5293E-08); the last surface of the table is 16 (printed 18). With the two
  numbers of surface 15 as printed the spot on the axis is three times as wide in x as in y.
- y^7 of surface 16 is printed as -1.1669E-08 and that of surface 14 as 1.1689E-08. Both are left as
  printed.
- The two freeform lenses have different glasses in the table.
- The spaces for an object at 800 mm are in the text, but not here.
