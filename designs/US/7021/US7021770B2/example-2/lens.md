# US7021770B2, example 2: four curved mirrors for a thin projection television

- lens: US7021770B2/example-2
- source: US7021770B2
- example: Example 2, in text.md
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
the middle of the screen at 50.9 degrees, so the whole path is only a few hundred mm deep.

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
- Stop: surface 5, diameter 29.
- Aperture: 29 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.36), (0, -4.36), (7.75, 0), (7.75, 4.36),
  (7.75, -4.36).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 105.4561 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -137.8169791 | -67.4554214 | mirror | surface S1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 43.2321 | air | stop, stop plane in air, surface APR in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 146.0493647 | -108.3258948 | mirror | surface S2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 126.7748479 | -149.4990321 | mirror | surface S3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -169.6352841 | -146.9153769 | mirror | surface S4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -200 | mirror | flat folding mirror, surface S5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 |  |  | -0.00273509 | 0.00690051 |
| x^0 y^2 |  |  | -0.00677427 | -0.0433336 |
| x^2 y^1 |  |  | 5.657850E-05 | -4.568270E-04 |
| x^0 y^3 |  |  | -4.686040E-05 | -0.00123194 |
| x^4 y^0 | -3.033580E-09 | 4.619690E-07 | -6.010324E-07 | -4.141560E-06 |
| x^2 y^2 | -6.067160E-09 | 9.239380E-07 | -2.627678E-07 | -1.087694E-05 |
| x^0 y^4 | -3.033580E-09 | 4.619690E-07 | -4.556214E-07 | -1.071955E-05 |
| x^4 y^1 |  |  | -3.943130E-08 | -3.526000E-08 |
| x^2 y^3 |  |  | -2.183170E-08 | -4.777830E-08 |
| x^0 y^5 |  |  | 1.290130E-09 | 4.563770E-08 |
| x^6 y^0 | -1.390520E-12 | -5.139320E-10 | -6.735822E-10 | 1.588119E-09 |
| x^4 y^2 | -4.171560E-12 | -1.541796E-09 | -1.076470600E-09 | 1.198291E-09 |
| x^2 y^4 | -4.171560E-12 | -1.541796E-09 | -3.769636E-10 | 6.442558100E-10 |
| x^0 y^6 | -1.390520E-12 | -5.139320E-10 | -4.437400E-12 | 1.660969E-09 |
| x^6 y^1 |  |  | -3.603080E-11 | 4.938250E-11 |
| x^4 y^3 |  |  | -2.181720E-11 | 1.446210E-11 |
| x^2 y^5 |  |  | -5.306380E-12 | 1.235890E-12 |
| x^0 y^7 |  |  | -1.181820E-12 | 1.230670E-11 |
| x^8 y^0 | 6.222460E-16 | 1.066770E-12 | -7.415833E-14 | -6.265684E-14 |
| x^6 y^2 | 2.488984E-15 | 4.267080E-12 | -6.175863200E-13 | 5.604064400E-13 |
| x^4 y^4 | 3.733476E-15 | 6.400620E-12 | -3.231689800E-13 | -9.399144E-14 |
| x^2 y^6 | 2.488984E-15 | 4.267080E-12 | -6.420002E-14 | -1.204875600E-13 |
| x^0 y^8 | 6.222460E-16 | 1.066770E-12 | -1.711423E-14 | 2.003566E-14 |
| x^8 y^1 |  |  | 2.282150E-15 | -1.312180E-15 |
| x^6 y^3 |  |  | -4.897800E-15 | 2.512800E-15 |
| x^4 y^5 |  |  | -2.628830E-15 | -2.119870E-15 |
| x^2 y^7 |  |  | -4.500280E-16 | -1.247380E-15 |
| x^0 y^9 |  |  | -1.011500E-16 | -1.823670E-16 |
| x^10 y^0 | -1.502630E-19 | -1.047510E-15 | 5.400809500E-17 | 6.368780E-19 |
| x^8 y^2 | -7.513150E-19 | -5.237550E-15 | 1.557907500E-17 | -7.805040E-18 |
| x^6 y^4 | -1.502630E-18 | -1.047510E-14 | -1.545415E-17 | 2.025610E-18 |
| x^4 y^6 | -1.502630E-18 | -1.047510E-14 | -8.600490E-18 | -9.341870E-18 |
| x^2 y^8 | -7.513150E-19 | -5.237550E-15 | -1.347535E-18 | -4.274100E-18 |
| x^0 y^10 | -1.502630E-19 | -1.047510E-15 | -2.444640E-19 | -8.183900E-19 |
| x^12 y^0 |  | 4.529490E-19 |  | 3.510730E-24 |
| x^10 y^2 |  | 2.717694E-18 |  | 2.106438E-23 |
| x^8 y^4 |  | 6.794235E-18 |  | 5.266095E-23 |
| x^6 y^6 |  | 9.058980E-18 |  | 7.021460E-23 |
| x^4 y^8 |  | 6.794235E-18 |  | 5.266095E-23 |
| x^2 y^10 |  | 2.717694E-18 |  | 2.106438E-23 |
| x^0 y^12 |  | 4.529490E-19 |  | 3.510730E-24 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -17.9518 | -0.1375096 | 0 | 0 | decenter first |
| 4 | 0 | 0.3636936 | -179.8624904 | 0 | -180 | decenter first |
| 6 | 0 | 3.2821 | 1.1803621 | 0 | 0 | decenter first |
| 8 | 0 | 4.5829863 | 177.025969 | 0 | -180 | decenter first |
| 10 | 0 | -2.2050471 | -159.6220172 | 0 | -180 | decenter first |
| 12 | 0 | 65.4628025 | -157.8283483 | 0 | -180 | decenter first |
| 14 | 0 | -540.0081 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 7.75 mm | 553.5 | mm | 3.3 | printed | table 1, half width of the projection surface |
| hy | half image height in y | from object height y = -4.36 mm to 4.36 mm | 311.3 | mm | 2.5 | printed | table 1, half height of the projection surface |
| a | angle of incidence on the screen | middle of the picture | 50.9 | deg | 0.2 | printed | table 1 |
| a_max | largest angle of incidence on the screen | whole picture | 65.8 | deg | 0.3 | printed | table 1 |
| a_min | smallest angle of incidence on the screen | whole picture | 24.7 | deg | 0.3 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The printed F-numbers on the side of the panel are 2.5 in height and 2.5 in width.
- The patent writes round terms A4 r⁴ to A12 r¹² and free-form terms side by side. Here the round
  terms are written out as powers of x and y and added to the others.
- The patent prints 311.3 mm as half the height of the picture. The upper edge lands at about 308
  mm, 1 % less; the lower edge and the width follow within 0.2 %, and the picture is sharp.
  Probably one of the printed digits is slightly off (a curvature of -0.005893 instead of
  -0.005895 on the last curved mirror would halve the difference), but this is not proven, so
  nothing was changed.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
