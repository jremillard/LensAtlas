# US7021770B2, example 3: four curved mirrors for a thin projection television

- lens: US7021770B2/example-3
- source: US7021770B2
- example: Example 3, in text.md
- type: projection
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Four curved mirrors and one flat folding mirror throw the picture of a small panel (8.72 mm x 15.5
mm) at a steep angle onto the screen of a thin television (622.6 mm x 1107 mm). The light meets
the middle of the screen at 50.7 degrees, so the whole path is only a few hundred mm deep.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as a point and three axis vectors in one coordinate
  system. The shifts, tilts and distances here were calculated from these numbers. In the patent x
  is the direction of the light, y the height and z the width; here z is the direction of the
  light, y the height and x the width.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the free-form terms by the two directions of the surface,
  as here.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5, diameter 25.6.
- Aperture: 25.6 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.36), (0, -4.36), (7.75, 0), (7.75, 4.36),
  (7.75, -4.36).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 91.6282 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -127.9754287 | -65.4244904 | mirror | surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 42.9522 | air | stop, stop plane in air, surface APR in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 147.4056604 | -104.6387942 | mirror | surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 119.1469081 | -146.9296516 | mirror | surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -170.0680272 | -150.0916949 | mirror | surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -200 | mirror | flat folding mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 |  |  | -0.00437752 | 0.00694508 |
| x^0 y^2 |  |  | -0.00785975 | -0.0428053 |
| x^2 y^1 |  |  | 2.255560E-05 | -4.590220E-04 |
| x^0 y^3 |  |  | -5.591860E-05 | -0.00122611 |
| x^4 y^0 | -4.909030E-09 | 4.940510E-07 | -7.747730E-08 | -4.055780E-06 |
| x^2 y^2 | -9.818060E-09 | 9.881020E-07 | -5.598296E-07 | -1.091911E-05 |
| x^0 y^4 | -4.909030E-09 | 4.940510E-07 | -6.102358E-07 | -1.070575E-05 |
| x^4 y^1 |  |  | -2.034770E-08 | -3.187430E-08 |
| x^2 y^3 |  |  | -2.362700E-08 | -4.802750E-08 |
| x^0 y^5 |  |  | -5.120960E-10 | 4.552020E-08 |
| x^6 y^0 | 1.953610E-12 | -1.333870E-10 | -6.286415E-10 | 1.596051E-09 |
| x^4 y^2 | 5.860830E-12 | -4.001610E-10 | -1.033927500E-09 | 1.240981E-09 |
| x^2 y^4 | 5.860830E-12 | -4.001610E-10 | -4.144085E-10 | 6.454196800E-10 |
| x^0 y^6 | 1.953610E-12 | -1.333870E-10 | -1.730760E-11 | 1.661251E-09 |
| x^6 y^1 |  |  | -3.829870E-11 | 4.929420E-11 |
| x^4 y^3 |  |  | -2.579650E-11 | 1.452600E-11 |
| x^2 y^5 |  |  | -5.547100E-12 | 1.245030E-12 |
| x^0 y^7 |  |  | -1.269120E-12 | 1.230940E-11 |
| x^8 y^0 | -4.949630E-15 | 1.434020E-13 | -4.525714E-14 | -6.573089E-14 |
| x^6 y^2 | -1.979852E-14 | 5.736080E-13 | -8.141305600E-13 | 5.540914400E-13 |
| x^4 y^4 | -2.969778E-14 | 8.604120E-13 | -3.572398400E-13 | -9.597144E-14 |
| x^2 y^6 | -1.979852E-14 | 5.736080E-13 | -6.776166E-14 | -1.205835600E-13 |
| x^0 y^8 | -4.949630E-15 | 1.434020E-13 | -1.812184E-14 | 1.998791E-14 |
| x^8 y^1 |  |  | -3.348890E-16 | -1.370890E-15 |
| x^6 y^3 |  |  | -7.460510E-15 | 2.440350E-15 |
| x^4 y^5 |  |  | -2.581910E-15 | -2.123320E-15 |
| x^2 y^7 |  |  | -5.257680E-16 | -1.247830E-15 |
| x^0 y^9 |  |  | -1.081310E-16 | -1.822450E-16 |
| x^10 y^0 | 3.528550E-18 | 5.163040E-17 | 6.920565500E-18 | 2.184710E-19 |
| x^8 y^2 | 1.764275E-17 | 2.581520E-16 | -7.252725E-19 | -7.873725E-18 |
| x^6 y^4 | 3.528550E-17 | 5.163040E-16 | -2.539894500E-17 | 1.752070E-18 |
| x^4 y^6 | 3.528550E-17 | 5.163040E-16 | -7.893395E-18 | -9.287890E-18 |
| x^2 y^8 | 1.764275E-17 | 2.581520E-16 | -1.829752500E-18 | -4.269995E-18 |
| x^0 y^10 | 3.528550E-18 | 5.163040E-17 | -2.754895E-19 | -8.153790E-19 |
| x^12 y^0 |  | -3.827080E-20 |  | 3.478880E-24 |
| x^10 y^2 |  | -2.296248E-19 |  | 2.087328E-23 |
| x^8 y^4 |  | -5.740620E-19 |  | 5.218320E-23 |
| x^6 y^6 |  | -7.654160E-19 |  | 6.957760E-23 |
| x^4 y^8 |  | -5.740620E-19 |  | 5.218320E-23 |
| x^2 y^10 |  | -2.296248E-19 |  | 2.087328E-23 |
| x^0 y^12 |  | -3.827080E-20 |  | 3.478880E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -16.6934 | 1.1173495 | 0 | 0 | decenter first |
| 4 | 0 | -11.0844978 | 178.8826505 | 0 | -180 | decenter first |
| 6 | 0 | 14.247 | -0.6073733 | 0 | 0 | decenter first |
| 8 | 0 | 3.206 | -177.9543733 | 0 | -180 | decenter first |
| 10 | 0 | 13.1013063 | -157.609385 | 0 | -180 | decenter first |
| 12 | 0 | 58.2716647 | -159.0476385 | 0 | -180 | decenter first |
| 14 | 0 | -532.106 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 7.75 mm | 553.5 | mm | 3.3 | printed | table 1, half width of the projection surface |
| hy | half image height in y | from object height y = -4.36 mm to 4.36 mm | 311.3 | mm | 2.5 | printed | table 1, half height of the projection surface |
| a | angle of incidence on the screen | middle of the picture | 50.7 | deg | 0.2 | printed | table 1 |
| a_max | largest angle of incidence on the screen | whole picture | 65.7 | deg | 0.3 | printed | table 1 |
| a_min | smallest angle of incidence on the screen | whole picture | 24.3 | deg | 0.3 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed F-numbers on the side of the panel are 2.6 in height and 2.5 in width.
- The patent writes round terms A4 r⁴ to A12 r¹² and free-form terms side by side. Here the round
  terms are written out as powers of x and y and added to the others.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
