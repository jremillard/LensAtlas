# US7086742B2, embodiment 4: projector whose picture can be moved over the wall

- lens: US7086742B2/embodiment-4
- source: US7086742B2
- example: Embodiment 4, in text.md
- type: projection
- elements: 8
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Four free-form mirrors form a picture of the small panel on a sphere around their exit pupil. Four
more free-form mirrors throw it onto a slanted wall as a picture of 60 inches without distortion.
These four can be turned together to move the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and its angles against the incoming middle
  ray. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 53 from surface 1.
- Stop: surface 3, diameter 13.
- Entrance pupil diameter: 13.
- Fields, object height in mm as (x, y): (0, 0), (0, 5.334), (0, -5.334), (7.112, 0), (7.112,
  5.334), (7.112, -5.334).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.8051891 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 57.62 | air | stop, surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -54.1903705 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -56.727425 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -66.941255 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -22.2962616 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -60.3052049 | mirror | surface 6 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -92.6545804 | mirror | surface 7 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -148.8930605 | mirror | surface 8 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -1787.3250173 | mirror | surface 9 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00618067 | 0.0176953 | -0.00647218 | -0.0029252 | 0.00102818 | -0.00256738 | 0.00193021 | -0.00199417 |
| x^0 y^2 | -0.00567352 | 0.0128852 | -0.00629389 | -0.00351643 | 0.00199546 | -0.00307938 | 0.00410051 | -0.00189688 |
| x^2 y^1 | 2.029730E-06 | 1.609090E-04 | 4.463860E-07 | 1.502010E-04 | 1.606330E-05 | 3.857930E-06 | -2.770650E-06 | -8.984190E-07 |
| x^0 y^3 | 1.815000E-06 | 1.308840E-04 | 6.679870E-08 | 1.180390E-04 | 2.174000E-05 | 3.824160E-06 | -7.820950E-06 | -2.782750E-07 |
| x^4 y^0 | -2.502240E-07 | 1.191910E-05 | -3.102740E-07 | 4.680960E-06 | 3.442640E-08 | -3.665010E-08 | 2.280820E-08 | -5.859890E-09 |
| x^2 y^2 | -4.784060E-07 | 2.165440E-05 | -5.108740E-07 | 1.292960E-05 | 6.728940E-07 | -5.670660E-08 | -3.090780E-07 | -1.762980E-08 |
| x^0 y^4 | -2.309460E-07 | 1.036040E-05 | -2.631670E-07 | 6.898740E-06 | -7.889420E-07 | -1.302950E-08 | -1.160100E-08 | -1.726730E-08 |
| x^4 y^1 | 2.110690E-10 | 1.304760E-07 | 1.419250E-09 | 9.916820E-08 | 7.263580E-08 | 5.859570E-10 | 6.685380E-10 | -1.276690E-11 |
| x^2 y^3 | 2.908760E-10 | 3.605970E-07 | -2.148650E-10 | 1.555970E-07 | 5.409360E-08 | 1.051700E-09 | 2.569770E-09 | -4.091960E-11 |
| x^0 y^5 | -1.134780E-10 | 8.121630E-08 | -2.111460E-09 | 7.028660E-08 | -7.993080E-08 | -1.411210E-09 | -1.112940E-08 | -1.052120E-11 |
| x^6 y^0 | -7.033530E-12 | 2.427650E-09 | 1.324740E-11 | -7.032340E-09 | 3.275480E-10 | -5.232170E-13 | 2.619650E-15 | -6.957210E-14 |
| x^4 y^2 | -6.791100E-12 | -7.566810E-09 | -7.648440E-12 | -1.592230E-08 | 1.467590E-09 | -2.687120E-12 | 2.035380E-11 | -1.189970E-13 |
| x^2 y^4 | -2.769670E-11 | 3.289220E-08 | -2.052880E-10 | -1.957000E-08 | 5.844750E-09 | -3.182070E-11 | 1.642970E-10 | -1.905210E-13 |
| x^0 y^6 | -4.927880E-12 | 1.310630E-09 | 7.008580E-12 | 1.140450E-08 | -6.302080E-09 | 5.790580E-11 | -1.031970E-09 | 5.633470E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.2033534 | 10 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -14.1 | 0 | 0 | decenter first |
| 6 | 0 | -13.6187167 | -174.206998 | 0 | 0 | decenter first |
| 8 | 0 | 20.541328 | -167.544386 | 0 | 0 | decenter first |
| 10 | 0 | -8.7657502 | -165.7402577 | 0 | 0 | decenter first |
| 12 | 0 | 8.8836996 | 171.2342644 | 0 | 0 | decenter first |
| 14 | 0 | -35.5028486 | 171.2038494 | 0 | 0 | decenter first |
| 16 | 0 | 36.8552185 | 167.2411819 | 0 | 0 | decenter first |
| 18 | 0 | -102.1562169 | 156.3058016 | 0 | 0 | decenter first |
| 20 | 0 | 339.4677805 | 167.3241314 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | the first four free-form mirrors, y direction | 24.5256 | mm | 0.1 | printed | text, focal length of the first optical system |
| hx | image height in x | half width of the picture, without its sign, object height x = 7.112 mm | 609.6 | mm | 7 | printed | text, size of the picture |
| hy | full image height in y | without its sign, from one edge of the panel to the other | 914.4 | mm | 10 | printed | text, size of the picture |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the place of the panel. Its distance (53.0 mm from the stop) and its
  tilt (10 degrees to the middle ray) were found by tracing: only with this tilt are the upper and
  the lower edge sharp.
- The blur (two times the rms radius) on the 60 inch screen is 0.2 to 2 mm, from the middle to the
  corners.
- The mirrors that move the picture stand in the middle position. Turning the last four mirrors
  together moves the picture over the wall.
- The patent writes the free-form surfaces in axes that keep their direction from mirror to
  mirror, so the z axis of every second one points against the light. This follows from the trace:
  with the axes as the text describes them there is no picture, and with these the picture has the
  printed size.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
