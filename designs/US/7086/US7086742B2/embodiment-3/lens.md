# US7086742B2, embodiment 3: projector whose picture can be moved over the wall

- lens: US7086742B2/embodiment-3
- source: US7086742B2
- example: Embodiment 3, in text.md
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
- Fields, object height in mm as (x, y): (0, 0), (0, 6.096), (0, -6.096), (8.128, 0), (8.128,
  6.096), (8.128, -6.096).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.8051891 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 50 | air | stop, surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -46.9827548 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -43.2959329 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -74.1896557 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -212.5073229 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -92.7947261 | mirror | surface 6 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -91.1304738 | mirror | surface 7 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -179.3073509 | mirror | surface 8 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -1771.5886527 | mirror | surface 9 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00690086 | -0.00341582 | -0.0042797 | -0.00157392 | -6.878490E-04 | -3.780020E-04 | 0.00261055 | -0.00260973 |
| x^0 y^2 | -0.00325998 | -4.957620E-04 | -0.00628009 | -0.00481418 | -2.717980E-04 | -6.108180E-04 | 0.00176831 | -0.00215655 |
| x^2 y^1 | -1.957730E-05 | 4.411560E-05 | -4.900680E-05 | 2.343540E-05 | 3.329270E-06 | 1.024330E-05 | 1.709960E-05 | -2.530140E-06 |
| x^0 y^3 | 1.413810E-05 | -8.243930E-06 | 2.664680E-05 | -9.598770E-06 | -4.323410E-06 | 1.452740E-06 | 1.542360E-05 | -1.893670E-06 |
| x^4 y^0 | -3.677780E-07 | 3.769440E-06 | -5.638790E-08 | 4.102060E-08 | 4.482900E-09 | 4.016020E-09 | -7.120610E-08 | -8.158500E-09 |
| x^2 y^2 | 4.508380E-07 | 1.912600E-06 | -7.964760E-07 | -8.377380E-07 | 1.917900E-08 | 2.159320E-09 | -1.467580E-07 | -2.280680E-08 |
| x^0 y^4 | -2.057420E-07 | -2.180580E-08 | -1.298240E-07 | 3.679750E-07 | 6.719670E-08 | -8.945030E-08 | 7.603590E-08 | -2.630360E-08 |
| x^4 y^1 | -1.832340E-09 | -1.020060E-07 | -8.311510E-09 | 1.670420E-09 | -4.591710E-11 | -4.060320E-10 | -2.502960E-09 | 1.075270E-12 |
| x^2 y^3 | 6.339710E-09 | 4.651710E-10 | -2.553200E-09 | 3.313060E-09 | -1.072490E-10 | -8.241230E-10 | -5.508050E-10 | -7.344610E-11 |
| x^0 y^5 | 1.189390E-09 | 3.658880E-09 | 8.804970E-10 | -4.210370E-09 | -1.009000E-10 | 8.943890E-11 | -4.714210E-10 | -7.504510E-11 |
| x^6 y^0 | -4.120340E-11 | 2.527920E-09 | 3.880430E-12 | 5.255530E-13 | 5.294770E-14 | -3.616560E-13 | -6.468580E-12 | -1.166840E-13 |
| x^4 y^2 | 2.452390E-11 | -6.418330E-09 | 3.715670E-10 | -8.889420E-11 | -1.394630E-14 | -3.042420E-12 | -1.868630E-11 | -1.468550E-13 |
| x^2 y^4 | 1.561070E-10 | 1.282010E-11 | -6.297760E-10 | -2.880140E-11 | 2.177780E-12 | -2.259390E-12 | 3.230970E-11 | -3.205100E-13 |
| x^0 y^6 | -2.623090E-11 | -1.181560E-10 | 1.436670E-10 | 9.485630E-11 | 8.931940E-12 | 1.039830E-12 | -7.873910E-11 | 1.928840E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.2033534 | 10 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 6 | 0 | -17.1023493 | -170.0021807 | 0 | 0 | decenter first |
| 8 | 0 | 24.9998518 | -169.9970888 | 0 | 0 | decenter first |
| 10 | 0 | -27.000946 | 175.0012823 | 0 | 0 | decenter first |
| 12 | 0 | 56.9402969 | 163.3597815 | 0 | 0 | decenter first |
| 14 | 0 | -57.1820304 | 171.3577651 | 0 | 0 | decenter first |
| 16 | 0 | 38.6778908 | 173.9974959 | 0 | 0 | decenter first |
| 18 | 0 | -99.3800544 | 164.1428436 | 0 | 0 | decenter first |
| 20 | 0 | 413.8343991 | 169.7182443 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | the first four free-form mirrors, y direction | 97.0044 | mm | 0.39 | printed | text, focal length of the first optical system |
| hx | image height in x | half width of the picture, without its sign, object height x = 8.128 mm | 609.6 | mm | 7 | printed | text, size of the picture |
| hy | full image height in y | without its sign, from one edge of the panel to the other | 914.4 | mm | 10 | printed | text, size of the picture |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the place of the panel. Its distance (53.0 mm from the stop) and its
  tilt (10 degrees to the middle ray) were found by tracing: only with this tilt are the upper and
  the lower edge sharp.
- The blur (two times the rms radius) on the 60 inch screen is 1 mm, from the middle to the
  corners.
- The mirrors that move the picture stand in the middle position. Turning the last four mirrors
  together moves the picture over the wall.
- The patent writes the free-form surfaces in axes that keep their direction from mirror to
  mirror, so the z axis of every second one points against the light. This follows from the trace:
  with the axes as the text describes them there is no picture, and with these the picture has the
  printed size.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
