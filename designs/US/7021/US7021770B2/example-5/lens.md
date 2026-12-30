# US7021770B2, example 5: four curved mirrors for a thin projection television

- lens: US7021770B2/example-5
- source: US7021770B2
- example: Example 5, in text.md
- type: projection
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Four curved mirrors and one flat folding mirror throw the picture of a small panel (9.72 mm x
17.26 mm) at a steep angle onto the screen of a thin television (498.2 mm x 885.6 mm). The light
meets the middle of the screen at 59.8 degrees, so the whole path is only a few hundred mm deep.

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
- Stop: surface 5, diameter 17.4.
- Aperture: 17.4 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.86), (0, -4.86), (8.63, 0), (8.63, 4.86),
  (8.63, -4.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 53.5704 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -91.4494742 | -13.5046772 | mirror | surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 51.4357 | air | stop, stop plane in air, surface APR in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 23.1513636 | -106.1816939 | mirror | surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 157.1338781 | -87.1256466 | mirror | surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -208.5940759 | -56.2571852 | mirror | surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -120 | mirror | flat folding mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00134491 | -0.00969251 | -0.00445623 | 0.00505181 |
| x^0 y^2 | -4.435840E-04 | -0.0166596 | -0.00389379 | 0.00309395 |
| x^2 y^1 | 1.893610E-06 | -2.445190E-04 | 9.382730E-06 | 2.550580E-05 |
| x^0 y^3 | 2.319830E-06 | -9.468000E-05 | -6.306570E-06 | 1.115830E-05 |
| x^4 y^0 | -1.525000E-07 | 2.139000E-06 | -7.518000E-08 | -2.122200E-08 |
| x^2 y^2 | -2.426000E-07 | -9.587000E-06 | -9.607000E-09 | 3.745830E-07 |
| x^0 y^4 | -4.190000E-08 | -6.992000E-06 | -1.495120E-07 | 8.494100E-08 |
| x^4 y^1 | -7.531810E-10 | -4.814060E-07 | -5.644460E-10 | -1.364750E-09 |
| x^2 y^3 | 1.790140E-09 | -5.706250E-07 | 2.037680E-09 | 4.511420E-09 |
| x^0 y^5 | 1.230980E-09 | -1.359810E-07 | 5.535030E-10 | 5.431110E-09 |
| x^6 y^0 | -2.200000E-11 | -1.540000E-09 | -2.583000E-13 | 3.200100E-12 |
| x^4 y^2 | 5.420000E-10 | -3.040000E-09 | -9.739200E-12 | -3.529160E-11 |
| x^2 y^4 | 9.990000E-10 | -1.364000E-08 | 2.648580E-11 | 1.990240E-11 |
| x^0 y^6 | 6.500000E-11 | -1.108000E-08 | 2.427340E-11 | 2.569518E-10 |
| x^6 y^1 |  |  | -1.900820E-14 | 5.949970E-14 |
| x^4 y^3 |  |  | -6.315780E-14 | -8.746260E-13 |
| x^2 y^5 |  |  | -3.302060E-14 | -7.194010E-13 |
| x^0 y^7 |  |  | 8.598980E-13 | 1.911270E-12 |
| x^8 y^0 | -4.051350E-12 | 7.409250E-11 | -4.856000E-17 | -1.619500E-16 |
| x^6 y^2 | -1.620540E-11 | 2.963700E-10 | 6.881200E-16 | 9.881600E-16 |
| x^4 y^4 | -2.430810E-11 | 4.445550E-10 | -1.383120E-15 | -7.207660E-15 |
| x^2 y^6 | -1.620540E-11 | 2.963700E-10 | 5.466200E-16 | -1.305474E-14 |
| x^0 y^8 | -4.051350E-12 | 7.409250E-11 | 3.919408E-14 | -7.960921E-14 |
| x^8 y^1 |  |  | 5.483440E-18 | -2.640650E-18 |
| x^6 y^3 |  |  | -4.248920E-18 | 4.550950E-17 |
| x^4 y^5 |  |  | 7.089080E-17 | 1.773160E-17 |
| x^2 y^7 |  |  | -2.976970E-16 | -7.934540E-17 |
| x^0 y^9 |  |  | 1.309340E-15 | -1.572090E-15 |
| x^10 y^0 | 3.013510E-14 | -7.608970E-13 | 7.150000E-21 | 8.210000E-21 |
| x^8 y^2 | 1.506755E-13 | -3.804485E-12 | 9.650000E-21 | 4.275000E-20 |
| x^6 y^4 | 3.013510E-13 | -7.608970E-12 | -4.250000E-20 | 4.905000E-19 |
| x^4 y^6 | 3.013510E-13 | -7.608970E-12 | 9.362000E-19 | 3.126000E-19 |
| x^2 y^8 | 1.506755E-13 | -3.804485E-12 | -5.501950E-18 | -1.308500E-19 |
| x^0 y^10 | 3.013510E-14 | -7.608970E-13 | 1.530607E-17 | -8.132427E-18 |
| x^12 y^0 |  | 1.942620E-15 |  | -2.994490E-25 |
| x^10 y^2 |  | 1.165572E-14 |  | -1.796694E-24 |
| x^8 y^4 |  | 2.913930E-14 |  | -4.491735E-24 |
| x^6 y^6 |  | 3.885240E-14 |  | -5.988980E-24 |
| x^4 y^8 |  | 2.913930E-14 |  | -4.491735E-24 |
| x^2 y^10 |  | 1.165572E-14 |  | -1.796694E-24 |
| x^0 y^12 |  | 1.942620E-15 |  | -2.994490E-25 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -15.8836 | 2.6366455 | 0 | 0 | decenter first |
| 4 | 0 | -1.7394824 | 177.3633545 | 0 | -180 | decenter first |
| 6 | 0 | -8.9385 | -6.9843071 | 0 | 0 | decenter first |
| 8 | 0 | -29.7832798 | -165.9851935 | 0 | -180 | decenter first |
| 10 | 0 | -49.6803633 | -161.4325885 | 0 | -180 | decenter first |
| 12 | 0 | 142.5137305 | -168.463088 | 0 | -180 | decenter first |
| 14 | 0 | -478.3923 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 8.63 mm | 442.8 | mm | 2.7 | printed | table 1, half width of the projection surface |
| hy | half image height in y | from object height y = -4.86 mm to 4.86 mm | 249.1 | mm | 2.0 | printed | table 1, half height of the projection surface |
| a | angle of incidence on the screen | middle of the picture | 59.8 | deg | 0.2 | printed | table 1 |
| a_max | largest angle of incidence on the screen | whole picture | 69.7 | deg | 0.3 | printed | table 1 |
| a_min | smallest angle of incidence on the screen | whole picture | 34.8 | deg | 0.3 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed F-numbers on the side of the panel are 3.7 in height and 3.5 in width.
- The patent writes round terms A4 r⁴ to A12 r¹² and free-form terms side by side. Here the round
  terms are written out as powers of x and y and added to the others.
- At an outer corner of the picture a few rays at the rim of the beam miss a mirror in the trace,
  because the high powers bend its surface steeply just outside the used part.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
