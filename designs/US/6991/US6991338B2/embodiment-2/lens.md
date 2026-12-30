# US6991338B2, embodiment 2: free-form mirrors for a slanted screen

- lens: US6991338B2/embodiment-2
- source: US6991338B2
- example: Embodiment 2, in text.md
- type: projection
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Six free-form mirrors throw the picture of a small panel (17.4 mm x 9.8 mm) onto a 60 inch screen
that is turned by 36 degrees to the light. The stop stands in front of all mirrors.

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

- Object at a distance of 53 from surface 1.
- Stop: surface 1, diameter 9.
- Aperture: 9 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.9), (0, -4.9), (8.7, 0), (8.7, 4.9), (8.7,
  -4.9).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 58.98 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -52.6008505 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 52.4748313 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -158.7092154 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 86.0672556 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -103.3630176 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 812.855665 | mirror | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00451239 | -0.00354988 | -1.247910E-04 | -0.00115647 | 6.272500E-05 | 0.00341829 |
| x^0 y^2 | -0.00337436 | -0.00276122 | -0.00203074 | -0.00332067 | -2.088320E-04 | 0.00346749 |
| x^2 y^1 | 2.011150E-05 | 1.206170E-04 | 5.257030E-05 | 2.014290E-05 | 1.214450E-06 | -1.329190E-05 |
| x^0 y^3 | 1.841350E-06 | -5.176290E-06 | -2.342340E-06 | -1.272960E-05 | 3.269880E-06 | -1.360360E-05 |
| x^4 y^0 | -9.608240E-08 | -3.475410E-07 | 1.344390E-08 | -3.801010E-08 | -8.322800E-09 | 9.730840E-09 |
| x^2 y^2 | -1.805980E-07 | -1.044230E-06 | 2.666520E-07 | 2.813100E-07 | 1.224000E-07 | 8.344530E-08 |
| x^0 y^4 | -1.217120E-07 | -4.321740E-07 | -7.494140E-08 | -3.785380E-07 | 1.264920E-07 | 8.777550E-08 |
| x^4 y^1 | 2.614990E-09 | 3.535320E-08 | 6.162350E-09 | 3.554850E-09 | 9.423550E-10 | 7.675480E-11 |
| x^2 y^3 | 2.195540E-09 | 2.094150E-08 | 1.457790E-09 | 7.147900E-10 | -8.050350E-10 | 8.187830E-11 |
| x^0 y^5 | -1.644110E-10 | -3.045820E-09 | -2.042060E-10 | -6.536470E-09 | 2.172740E-10 | -3.723490E-10 |
| x^6 y^0 | -3.560810E-13 | -5.054410E-11 | 2.462390E-11 | 2.470260E-12 | -1.773960E-12 | -2.219150E-13 |
| x^4 y^2 | 2.370550E-12 | -8.217420E-10 | 1.032690E-10 | -6.122100E-11 | -1.105660E-11 | 7.110810E-13 |
| x^2 y^4 | 4.433970E-12 | -6.767690E-11 | 2.583860E-12 | 1.107130E-10 | 4.189440E-13 | -1.714320E-12 |
| x^0 y^6 | 2.783950E-11 | 7.928580E-11 | 8.096160E-12 | -5.571250E-10 | -1.580050E-10 | 1.504740E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 17 | 0 | 0 | decenter first |
| 4 | 0 | 16.0837846 | -12 | 0 | 0 | decenter first |
| 6 | 0 | 29.0841569 | -8 | 0 | 0 | decenter first |
| 8 | 0 | 60.9196869 | 38 | 0 | 0 | decenter first |
| 10 | 0 | -26.3123926 | 37 | 0 | 0 | decenter first |
| 12 | 0 | 37.6222952 | 37 | 0 | 0 | decenter first |
| 14 | 0 | -248.5197936 | -19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 8.7 mm | 664.1 | mm | 2 | printed | text, size of the screen |
| hy | image height in y | object height y = 4.9 mm | 373.6 | mm | 2 | printed | text, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the angle of surface 7 is printed as -71.00 degrees. With it the z axis of the surface
  points the wrong way and there is no picture. With -109.00 (71 less 180) the middle ray meets
  every printed point within 0.11 mm, the blur is about 0.2 mm on the screen and the picture has
  the printed size.
- The patent does not print the distance of the panel. 53.0 mm in front of the stop gives the
  sharpest picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
