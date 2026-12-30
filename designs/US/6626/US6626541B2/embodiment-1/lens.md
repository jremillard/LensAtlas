# US6626541B2, embodiment 1: free-form mirrors for a slanted screen

- lens: US6626541B2/embodiment-1
- source: US6626541B2
- example: Embodiment 1, in text.md
- type: projection
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Six mirrors with free-form surfaces throw the picture of a small panel (10.8 mm x 19.2 mm) onto a
60 inch screen that is turned by 42 degrees to the light. The stop stands in front of all mirrors.
There is one intermediate image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 83 from surface 1.
- Stop: surface 1, diameter 9.
- Aperture: 9 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 5.4), (0, -5.4), (9.6, 0), (9.6, 5.4), (9.6,
  -5.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.26 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -43.1844423 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 41.3733621 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -36.7363124 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 46.5127251 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -94.44518 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 903.4503516 | mirror | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00486771 | -0.00325444 | -2.566070E-04 | -0.00365447 | -0.00244681 | 0.00598505 |
| x^0 y^2 | -0.00449687 | -0.00353809 | -0.00130032 | -0.00166701 | -3.703140E-04 | 0.00377979 |
| x^2 y^1 | 1.241780E-05 | 1.325670E-04 | 1.321740E-04 | 2.029100E-04 | 3.260440E-05 | -3.811150E-05 |
| x^0 y^3 | 5.692100E-06 | 4.170130E-05 | 4.435610E-06 | 2.012070E-05 | 1.345210E-06 | -1.579530E-05 |
| x^4 y^0 | -1.426720E-07 | -4.457440E-07 | 7.681760E-07 | 5.378300E-07 | -7.661550E-08 | -2.342070E-07 |
| x^2 y^2 | -2.548830E-07 | -1.519870E-06 | 1.009600E-06 | -1.013460E-06 | 1.403800E-08 | 1.918020E-07 |
| x^0 y^4 | -1.519600E-07 | -9.986230E-07 | -2.625530E-08 | 4.134820E-07 | 3.102350E-07 | 9.470790E-08 |
| x^4 y^1 | -1.826220E-09 | -1.730830E-08 | 1.206500E-08 | 2.225340E-09 | 2.029250E-09 | 4.881380E-09 |
| x^2 y^3 | -4.095630E-09 | -9.557790E-09 | 8.376950E-09 | 2.137580E-08 | 1.332760E-08 | 1.523270E-09 |
| x^0 y^5 | -2.467930E-10 | 1.307090E-08 | 1.740310E-09 | 1.694260E-10 | 1.212190E-09 | 5.930450E-10 |
| x^6 y^0 | -7.591350E-12 | -2.136460E-11 | 6.137420E-11 | -2.176670E-10 | -1.137020E-11 | 1.153060E-11 |
| x^4 y^2 | -2.020390E-10 | -4.305730E-10 | 2.965190E-10 | -3.646160E-10 | 5.226980E-11 | -5.863930E-11 |
| x^2 y^4 | -1.540690E-10 | -6.973420E-11 | 1.743840E-10 | -4.193860E-10 | 1.310440E-10 | -7.006970E-12 |
| x^0 y^6 | -6.216290E-11 | -5.655290E-10 | -1.369270E-11 | -1.101320E-10 | -7.878770E-11 | -1.738380E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -17.67 | 0 | 0 | decenter first |
| 4 | 0 | -13.761295 | 9.38 | 0 | 0 | decenter first |
| 6 | 0 | -21.1463144 | -9.1 | 0 | 0 | decenter first |
| 8 | 0 | -26.8580779 | 2.89 | 0 | 0 | decenter first |
| 10 | 0 | -37.7378974 | 16.56 | 0 | 0 | decenter first |
| 12 | 0 | -39.1102056 | 2.65 | 0 | 0 | decenter first |
| 14 | 0 | -424.16786 | -16.85 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | -13.7 | mm | 0.055 | printed | text, f1(90) and f1(0) |
| fy | focal length | y direction | -17.83 | mm | 0.071 | printed | text, f1(90) and f1(0) |
| hx | image height in x | object height x = 9.6 mm | 664 | mm | 2 | printed | text, size of the screen |
| hy | image height in y | object height y = 5.4 mm | 373.5 | mm | 2 | printed | text, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the distance of the panel. 83.0 mm in front of the stop gives a sharp
  picture of the printed size; there the blur is 0.1 to 0.25 mm on the screen.
- The focal lengths are those of a thin bundle around the middle ray, in the two directions. The
  minus sign is the patent's: there is one intermediate image.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
