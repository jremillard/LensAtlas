# US7021770B2, example 1: four curved mirrors for a thin projection television

- lens: US7021770B2/example-1
- source: US7021770B2
- example: Example 1, in text.md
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
mm) at a steep angle onto the screen of a thin television (684.8 mm x 1217.6 mm). The light meets
the middle of the screen at 52.1 degrees, so the whole path is only a few hundred mm deep.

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
- Stop: surface 5, diameter 17.8.
- Aperture: 17.8 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.36), (0, -4.36), (7.75, 0), (7.75, 4.36),
  (7.75, -4.36).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 75.2186 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -116.8497312 | -58.6915822 | mirror | surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 58.705 | air | stop, stop plane in air, surface APR in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 135.8326542 | -114.7144898 | mirror | surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 134.3363783 | -157.2507743 | mirror | surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -166.8056714 | -159.6721215 | mirror | surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -200 | mirror | flat folding mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 7 | surface 9 | surface 11 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 |  | -0.00507015 | 0.00698217 |
| x^0 y^2 |  | -0.00741333 | -0.0435314 |
| x^2 y^1 |  | -8.652370E-06 | -4.700940E-04 |
| x^0 y^3 |  | -4.061750E-05 | -0.00123693 |
| x^4 y^0 | 6.167410E-07 | 2.278135E-07 | -3.922170E-06 |
| x^2 y^2 | 1.233482E-06 | -7.491000E-07 | -1.093654E-05 |
| x^0 y^4 | 6.167410E-07 | -2.842895E-07 | -1.072130E-05 |
| x^4 y^1 |  | -2.082210E-09 | -3.088250E-08 |
| x^2 y^3 |  | -1.885950E-08 | -4.736270E-08 |
| x^0 y^5 |  | 2.153480E-09 | 4.575180E-08 |
| x^6 y^0 | 5.218150E-10 | -3.902995E-10 | 1.573164E-09 |
| x^4 y^2 | 1.565445E-09 | -7.481385E-10 | 1.206513E-09 |
| x^2 y^4 | 1.565445E-09 | -3.565885E-10 | 6.441337030E-10 |
| x^0 y^6 | 5.218150E-10 | -3.078800E-12 | 1.661134E-09 |
| x^6 y^1 |  | -2.290030E-11 | 4.880640E-11 |
| x^4 y^3 |  | -2.412170E-11 | 1.429780E-11 |
| x^2 y^5 |  | -5.411090E-12 | 1.208400E-12 |
| x^0 y^7 |  | -1.115850E-12 | 1.230540E-11 |
| x^8 y^0 | -1.026860E-12 | 6.109400E-16 | -7.154554E-14 |
| x^6 y^2 | -4.107440E-12 | -4.973210800E-13 | 5.618294400E-13 |
| x^4 y^4 | -6.161160E-12 | -3.324856200E-13 | -9.387994E-14 |
| x^2 y^6 | -4.107440E-12 | -6.183338E-14 | -1.202935600E-13 |
| x^0 y^8 | -1.026860E-12 | -1.652817E-14 | 2.006586E-14 |
| x^8 y^1 |  | 8.966570E-17 | -1.367690E-15 |
| x^6 y^3 |  | -4.743850E-15 | 2.578050E-15 |
| x^4 y^5 |  | -2.114590E-15 | -2.115130E-15 |
| x^2 y^7 |  | -4.147940E-16 | -1.247180E-15 |
| x^0 y^9 |  | -1.000000E-16 | -1.823260E-16 |
| x^10 y^0 | 2.001420E-15 | 5.919260E-19 | 8.560430E-19 |
| x^8 y^2 | 1.000710E-14 | 3.004430E-19 | -7.734370E-18 |
| x^6 y^4 | 2.001420E-14 | -1.675217E-17 | 2.201470E-18 |
| x^4 y^6 | 2.001420E-14 | -5.141580E-18 | -9.355070E-18 |
| x^2 y^8 | 1.000710E-14 | -1.210955E-18 | -4.292130E-18 |
| x^0 y^10 | 2.001420E-15 | -2.379050E-19 | -8.205740E-19 |
| x^12 y^0 | -1.172760E-18 |  | 3.578340E-24 |
| x^10 y^2 | -7.036560E-18 |  | 2.147004E-23 |
| x^8 y^4 | -1.759140E-17 |  | 5.367510E-23 |
| x^6 y^6 | -2.345520E-17 |  | 7.156680E-23 |
| x^4 y^8 | -1.759140E-17 |  | 5.367510E-23 |
| x^2 y^10 | -7.036560E-18 |  | 2.147004E-23 |
| x^0 y^12 | -1.172760E-18 |  | 3.578340E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.4793 | -4.8069402 | 0 | 0 | decenter first |
| 4 | 0 | -15.1141916 | -175.1930598 | 0 | -180 | decenter first |
| 6 | 0 | 9.7272 | -1.5529566 | 0 | 0 | decenter first |
| 8 | 0 | 16.6062638 | -173.1338245 | 0 | -180 | decenter first |
| 10 | 0 | 26.5309648 | -153.4695027 | 0 | -180 | decenter first |
| 12 | 0 | 45.2816847 | -158.7827216 | 0 | -180 | decenter first |
| 14 | 0 | -547.8375 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 7.75 mm | 608.8 | mm | 3.7 | printed | table 1, half width of the projection surface |
| hy | half image height in y | from object height y = -4.36 mm to 4.36 mm | 342.4 | mm | 2.7 | printed | table 1, half height of the projection surface |
| a | angle of incidence on the screen | middle of the picture | 52.1 | deg | 0.2 | printed | table 1 |
| a_max | largest angle of incidence on the screen | whole picture | 67.3 | deg | 0.3 | printed | table 1 |
| a_min | smallest angle of incidence on the screen | whole picture | 24.0 | deg | 0.3 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed F-numbers on the side of the panel are 3.5 in height and 3.4 in width.
- The patent writes round terms A4 r⁴ to A12 r¹² and free-form terms side by side. Here the round
  terms are written out as powers of x and y and added to the others.
- At an outer corner of the picture a few rays at the rim of the beam miss a mirror in the trace,
  because the high powers bend its surface steeply just outside the used part.
- Examples 1-b and 1-c of the patent are the same mirrors with the flat mirror at another place;
  they are not listed separately.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
