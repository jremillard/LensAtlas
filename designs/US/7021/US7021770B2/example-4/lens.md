# US7021770B2, example 4: four curved mirrors for a thin projection television

- lens: US7021770B2/example-4
- source: US7021770B2
- example: Example 4, in text.md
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
meets the middle of the screen at 61.3 degrees, so the whole path is only a few hundred mm deep.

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
- Stop: surface 3, diameter 13.5.
- Aperture: 13.5 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.86), (0, -4.86), (8.63, 0), (8.63, 4.86),
  (8.63, -4.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 61.8029 | air | stop, stop plane in air, surface APR in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -79.5355126 | -89.3174739 | mirror | surface S1 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 22.7148828 | -92.5202682 | mirror | surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 116.0092807 | -93.0352755 | mirror | surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -598.0861244 | -46.0638847 | mirror | surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -110 | mirror | flat folding mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.00159252 | -0.00949763 | -0.00695327 | 0.00785586 |
| x^0 y^2 | 0.00200884 | -0.0142523 | -0.00661267 | 0.00363408 |
| x^2 y^1 | 1.652600E-06 | -2.413890E-04 | -1.541970E-06 | 1.308990E-04 |
| x^0 y^3 | 1.915780E-06 | -1.327370E-04 | -6.627830E-06 | 5.600330E-05 |
| x^4 y^0 | 1.228110E-07 | -2.566000E-06 | -6.658000E-08 | -1.955100E-07 |
| x^2 y^2 | 2.830900E-07 | -1.021000E-05 | -1.475940E-07 | 2.969340E-06 |
| x^0 y^4 | 1.533490E-07 | -5.872000E-06 | -1.262340E-07 | 1.290080E-06 |
| x^4 y^1 | -3.300090E-10 | -6.985020E-07 | 1.877030E-09 | -1.636100E-08 |
| x^2 y^3 | 4.760420E-11 | -9.611070E-07 | 5.198010E-09 | 5.894530E-08 |
| x^0 y^5 | 2.208630E-10 | -3.446100E-07 | 3.399880E-09 | 4.095060E-08 |
| x^6 y^0 | 1.584000E-11 | 1.161000E-08 | -6.745400E-12 | -5.451900E-12 |
| x^4 y^2 | 4.769000E-11 | 3.972000E-08 | -5.616400E-12 | -9.125515E-10 |
| x^2 y^4 | 6.665000E-11 | 2.582000E-08 | 3.396260E-11 | 9.523635E-10 |
| x^0 y^6 | 2.032000E-11 | 9.580000E-09 | 5.378800E-12 | 9.470875E-10 |
| x^6 y^1 |  |  | -2.380380E-13 | 3.812510E-14 |
| x^4 y^3 |  |  | -6.691820E-13 | -3.487020E-11 |
| x^2 y^5 |  |  | -1.620110E-12 | -2.476750E-12 |
| x^0 y^7 |  |  | -8.251230E-13 | -4.184560E-12 |
| x^8 y^0 | 9.719420E-15 | -6.342460E-11 | -2.539700E-16 | -1.541730E-15 |
| x^6 y^2 | 3.887768E-14 | -2.536984E-10 | -1.399400E-16 | 1.071964800E-13 |
| x^4 y^4 | 5.831652E-14 | -3.805476E-10 | -6.520860E-15 | -7.169362800E-13 |
| x^2 y^6 | 3.887768E-14 | -2.536984E-10 | -1.251240E-15 | -7.364535200E-13 |
| x^0 y^8 | 9.719420E-15 | -6.342460E-11 | -7.088890E-15 | -4.873313800E-13 |
| x^8 y^1 |  |  | 1.526450E-17 | 1.702760E-16 |
| x^6 y^3 |  |  | 5.421450E-18 | 6.667340E-15 |
| x^4 y^5 |  |  | 2.583440E-16 | -1.057520E-14 |
| x^2 y^7 |  |  | 5.211440E-16 | -1.319250E-14 |
| x^0 y^9 |  |  | -2.475990E-18 | -6.371460E-15 |
| x^10 y^0 | -4.326200E-18 | 1.112180E-13 | 3.631000E-20 | 1.425620E-18 |
| x^8 y^2 | -2.163100E-17 | 5.560900E-13 | 1.860000E-20 | 5.075600E-18 |
| x^6 y^4 | -4.326200E-17 | 1.112180E-12 | -1.252600E-18 | 1.133032E-16 |
| x^4 y^6 | -4.326200E-17 | 1.112180E-12 | 6.155200E-18 | -1.230254E-16 |
| x^2 y^8 | -2.163100E-17 | 5.560900E-13 | -2.649000E-19 | -2.417060E-17 |
| x^0 y^10 | -4.326200E-18 | 1.112180E-13 | 2.119960E-18 | -3.476108E-17 |
| x^12 y^0 |  | -2.012340E-16 |  | -1.049210E-22 |
| x^10 y^2 |  | -1.207404E-15 |  | -6.295260E-22 |
| x^8 y^4 |  | -3.018510E-15 |  | -1.573815E-21 |
| x^6 y^6 |  | -4.024680E-15 |  | -2.098420E-21 |
| x^4 y^8 |  | -3.018510E-15 |  | -1.573815E-21 |
| x^2 y^10 |  | -1.207404E-15 |  | -6.295260E-22 |
| x^0 y^12 |  | -2.012340E-16 |  | -1.049210E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -8 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -12.3753 | -0.3036648 | 0 | 0 | decenter first |
| 6 | 0 | -18.3812822 | -174.0838024 | 0 | -180 | decenter first |
| 8 | 0 | -29.225067 | 179.9538215 | 0 | -180 | decenter first |
| 10 | 0 | -29.2699619 | -160.9568016 | 0 | -180 | decenter first |
| 12 | 0 | 128.3078849 | -155.2980903 | 0 | -180 | decenter first |
| 14 | 0 | -472.0624 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 8.63 mm | 442.8 | mm | 2.7 | printed | table 1, half width of the projection surface |
| hy | half image height in y | from object height y = -4.86 mm to 4.86 mm | 249.1 | mm | 2.0 | printed | table 1, half height of the projection surface |
| a | angle of incidence on the screen | middle of the picture | 61.3 | deg | 0.2 | printed | table 1 |
| a_max | largest angle of incidence on the screen | whole picture | 71.4 | deg | 0.3 | printed | table 1 |
| a_min | smallest angle of incidence on the screen | whole picture | 35.9 | deg | 0.3 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed F-numbers on the side of the panel are 3.6 in height and 3.5 in width.
- The patent writes round terms A4 r⁴ to A12 r¹² and free-form terms side by side. Here the round
  terms are written out as powers of x and y and added to the others.
- At an outer corner of the picture a few rays at the rim of the beam miss a mirror in the trace,
  because the high powers bend its surface steeply just outside the used part.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
