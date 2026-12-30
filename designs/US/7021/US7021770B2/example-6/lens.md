# US7021770B2, example 6: four curved mirrors for a thin projection television

- lens: US7021770B2/example-6
- source: US7021770B2
- example: Example 6, in text.md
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
17.26 mm) at a steep angle onto the screen of a thin television (684.8 mm x 1217.6 mm). The light
meets the middle of the screen at 64.3 degrees, so the whole path is only a few hundred mm deep.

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
- Stop: surface 5, diameter 12.5.
- Aperture: 12.5 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.86), (0, -4.86), (8.63, 0), (8.63, 4.86),
  (8.63, -4.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 52.4807 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -119.7318008 | -38.3872873 | mirror | surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 26.5314 | air | stop, stop plane in air, surface APR in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 35.9272832 | -127.3062327 | mirror | surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 250 | -93.9919545 | mirror | surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -247.2799209 | -58.4600365 | mirror | surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -145 | mirror | flat folding mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00274651 | -0.00134309 | -0.00347325 | 0.00508913 |
| x^0 y^2 | -0.00200942 | -0.00766855 | -0.00319555 | 0.0028303 |
| x^2 y^1 | 1.569850E-06 | -2.476690E-04 | 3.839200E-06 | 2.791530E-05 |
| x^0 y^3 | 2.139470E-06 | -1.055890E-04 | -4.895980E-06 | 9.525980E-06 |
| x^4 y^0 | -2.763000E-07 | 1.008900E-05 | -2.638400E-08 | -1.793984E-08 |
| x^2 y^2 | -4.534000E-07 | 6.029000E-06 | 1.884800E-08 | 3.667924E-07 |
| x^0 y^4 | -1.898000E-07 | 1.078000E-06 | -1.080630E-07 | 9.418320E-08 |
| x^4 y^1 | -1.181740E-09 | -4.184130E-07 | -6.365630E-11 | -1.048410E-09 |
| x^2 y^3 | 7.562320E-10 | -6.770250E-07 | 1.424880E-09 | 4.577700E-09 |
| x^0 y^5 | 1.032530E-09 | -2.200480E-07 | -6.213250E-10 | 4.293360E-09 |
| x^6 y^0 | 7.500000E-11 | 1.560000E-08 | -2.347000E-13 | 1.560100E-12 |
| x^4 y^2 | 1.990000E-10 | 4.893000E-08 | -4.167600E-12 | -2.673850E-11 |
| x^2 y^4 | 4.350000E-10 | 3.509000E-08 | 8.586400E-12 | 5.383750E-11 |
| x^0 y^6 | 1.400000E-10 | 5.920000E-09 | 5.116170E-11 | 1.568889E-10 |
| x^6 y^1 |  |  | -1.118490E-14 | 1.670180E-14 |
| x^4 y^3 |  |  | -1.101350E-13 | -6.246860E-13 |
| x^2 y^5 |  |  | -1.493910E-13 | 6.921910E-14 |
| x^0 y^7 |  |  | 1.217150E-12 | 1.039500E-12 |
| x^8 y^0 | -3.590700E-13 | 1.287740E-10 | -1.602000E-17 | -6.406000E-17 |
| x^6 y^2 | -1.436280E-12 | 5.150960E-10 | 1.128600E-16 | 7.775000E-16 |
| x^4 y^4 | -2.154420E-12 | 7.726440E-10 | -3.740600E-16 | -7.464200E-15 |
| x^2 y^6 | -1.436280E-12 | 5.150960E-10 | -2.219440E-15 | -9.955800E-15 |
| x^0 y^8 | -3.590700E-13 | 1.287740E-10 | -4.753118E-15 | -4.162670E-14 |
| x^8 y^1 |  |  | 7.818350E-19 | -1.893840E-19 |
| x^6 y^3 |  |  | 1.719140E-18 | 2.547040E-17 |
| x^4 y^5 |  |  | 3.415380E-17 | -4.946810E-17 |
| x^2 y^7 |  |  | -8.785330E-17 | -1.397270E-16 |
| x^0 y^9 |  |  | -2.253330E-16 | -7.838330E-16 |
| x^10 y^0 | 3.893950E-16 | -1.954830E-12 | 1.210000E-21 | 3.930000E-21 |
| x^8 y^2 | 1.946975E-15 | -9.774150E-12 | 1.350000E-21 | 9.950000E-21 |
| x^6 y^4 | 3.893950E-15 | -1.954830E-11 | 1.790000E-20 | 2.040000E-19 |
| x^4 y^6 | 3.893950E-15 | -1.954830E-11 | 3.245000E-19 | -1.859000E-19 |
| x^2 y^8 | 1.946975E-15 | -9.774150E-12 | -1.094050E-18 | -6.075500E-19 |
| x^0 y^10 | 3.893950E-16 | -1.954830E-12 | -6.763200E-19 | -3.906170E-18 |
| x^12 y^0 |  | 7.653600E-15 |  |  |
| x^10 y^2 |  | 4.592160E-14 |  |  |
| x^8 y^4 |  | 1.148040E-13 |  |  |
| x^6 y^6 |  | 1.530720E-13 |  |  |
| x^4 y^8 |  | 1.148040E-13 |  |  |
| x^2 y^10 |  | 4.592160E-14 |  |  |
| x^0 y^12 |  | 7.653600E-15 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -11.1468 | 0.8709159 | 0 | 0 | decenter first |
| 4 | 0 | -6.4374214 | 179.1290841 | 0 | -180 | decenter first |
| 6 | 0 | -3.8218 | -6.5692471 | 0 | 0 | decenter first |
| 8 | 0 | -33.4838081 | -167.4955252 | 0 | -180 | decenter first |
| 10 | 0 | -48.4826413 | -158.5372877 | 0 | -180 | decenter first |
| 12 | 0 | 147.6299631 | -164.4725153 | 0 | -180 | decenter first |
| 14 | 0 | -626.5924 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 8.63 mm | 608.8 | mm | 3.7 | printed | table 1, half width of the projection surface |
| hy | half image height in y | from object height y = -4.86 mm to 4.86 mm | 342.4 | mm | 2.7 | printed | table 1, half height of the projection surface |
| a | angle of incidence on the screen | middle of the picture | 64.3 | deg | 0.2 | printed | table 1 |
| a_max | largest angle of incidence on the screen | whole picture | 73.2 | deg | 0.3 | printed | table 1 |
| a_min | smallest angle of incidence on the screen | whole picture | 40.2 | deg | 0.3 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed F-numbers on the side of the panel are 3.4 in height and 3.3 in width.
- The patent writes round terms A4 r⁴ to A12 r¹² and free-form terms side by side. Here the round
  terms are written out as powers of x and y and added to the others.
- Misprints: in the table of the last curved mirror two exponents are printed as 10^4 where the
  other terms and the trace ask for 10^-4.
- At an outer corner of the picture a few rays at the rim of the beam miss a mirror in the trace,
  because the high powers bend its surface steeply just outside the used part.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
