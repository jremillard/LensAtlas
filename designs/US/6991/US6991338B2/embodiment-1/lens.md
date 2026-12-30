# US6991338B2, embodiment 1: free-form mirrors for a slanted screen

- lens: US6991338B2/embodiment-1
- source: US6991338B2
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

Six free-form mirrors throw the picture of a small panel (9.6 mm x 7.2 mm) onto a 30 inch screen
that is turned by 32 degrees to the light. The stop stands in front of all mirrors.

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
- Stop: surface 1, diameter 14.
- Aperture: 14 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 3.6), (0, -3.6), (4.8, 0), (4.8, 3.6), (4.8,
  -3.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.26 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -33.2904001 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 31.1875239 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -32.8877647 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 54.3816966 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -51.6856736 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 653.3358563 | mirror | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00514835 | -0.00260698 | -0.00112421 | -0.00640212 | 0.00161685 | 0.00693803 |
| x^0 y^2 | -0.00459271 | -0.00328358 | -0.00174583 | -4.331940E-04 | 0.00438588 | 0.00829142 |
| x^2 y^1 | -9.057520E-06 | 2.333310E-05 | 1.636080E-04 | 4.763240E-04 | 2.357750E-04 | 4.646180E-05 |
| x^0 y^3 | -3.366910E-06 | 2.733140E-07 | 1.930110E-05 | 4.315790E-05 | 5.902860E-05 | 4.873590E-05 |
| x^4 y^0 | -1.684100E-07 | -3.753070E-07 | -3.399860E-07 | -3.661990E-06 | -5.603260E-07 | 1.066960E-07 |
| x^2 y^2 | -5.437390E-07 | -2.774830E-06 | -5.333920E-07 | -8.473990E-06 | 6.555430E-06 | -7.179210E-08 |
| x^0 y^4 | -2.089700E-07 | -8.499030E-07 | -4.845550E-07 | -6.060410E-07 | -1.991810E-06 | 6.547900E-07 |
| x^4 y^1 | 1.499910E-09 | 4.467500E-08 | 3.587710E-08 | 3.323880E-07 | 2.368860E-07 | 4.053980E-09 |
| x^2 y^3 | 1.147500E-09 | 3.705750E-08 | 9.813730E-09 | 1.445210E-07 | 2.021940E-09 | 1.108250E-08 |
| x^0 y^5 | -2.723260E-10 | 4.829060E-10 | -4.503320E-09 | -2.853100E-09 | -1.458520E-09 | 5.779590E-09 |
| x^6 y^0 | 3.670530E-12 | 1.248820E-10 | 6.137030E-10 | 8.907730E-10 | 4.320040E-09 | 2.407300E-11 |
| x^4 y^2 | 1.830160E-11 | 4.800800E-10 | 2.394540E-09 | -1.295100E-08 | 7.769360E-09 | 3.765940E-11 |
| x^2 y^4 | -8.688350E-11 | -1.251910E-09 | -2.161860E-10 | -7.232960E-10 | 3.834030E-09 | 1.458780E-10 |
| x^0 y^6 | -3.533630E-11 | -4.541600E-10 | -2.442070E-10 | -1.620050E-10 | 2.085280E-09 | 1.618730E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 4 | 0 | -10.8118713 | 9 | 0 | 0 | decenter first |
| 6 | 0 | -15.8944912 | 7 | 0 | 0 | decenter first |
| 8 | 0 | -11.9695251 | 5 | 0 | 0 | decenter first |
| 10 | 0 | -25.358635 | 5 | 0 | 0 | decenter first |
| 12 | 0 | -18.8062769 | -30 | 0 | 0 | decenter first |
| 14 | 0 | 115.1940686 | 22 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 4.8 mm | 304.8 | mm | 2 | printed | text, size of the screen |
| hy | image height in y | object height y = 3.6 mm | 228.6 | mm | 2 | printed | text, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the distance of the panel. 83.0 mm in front of the stop gives a sharp
  picture of the printed size; there the blur is below 0.2 mm on the screen.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
