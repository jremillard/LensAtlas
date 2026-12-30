# US7086742B2, embodiment 5: projector whose picture can be moved over the wall

- lens: US7086742B2/embodiment-5
- source: US7086742B2
- example: Embodiment 5, in text.md
- type: projection
- elements: 16
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens group forms a picture of the small panel on a sphere around its stop. Four more free-form
mirrors throw it onto a slanted wall as a picture of 60 inches without distortion. Two flat
mirrors near the stop can be turned to move the picture.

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
- The patent gives the place of each surface as X, Y, Z and its angles against the incoming middle
  ray. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -7.95 from surface 1.
- Stop: surface 18, a flat mirror.
- Aperture: not given in the text.
- Fields, object height in mm as (x, y): (0, 0), (0, 5.334), (0, -5.334), (7.112, 0), (7.112,
  5.334), (7.112, -5.334).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 44 | 1.755199 / 27.51 | surface 1 in the patent |
| 2 | sphere | infinity | 44.4 | air | surface 2 in the patent |
| 3 | sphere | -375.917 | 10 | 1.618 / 63.33 | surface 3 in the patent |
| 4 | sphere | -141.592 | 47.72 | air | surface 4 in the patent |
| 5 | sphere | 264.516 | 10 | 1.740769 / 27.79 | surface 5 in the patent |
| 6 | sphere | 79.671 | 26.99 | 1.618 / 63.33 | surface 6 in the patent |
| 7 | sphere | -148.444 | 4.3 | air | surface 7 in the patent |
| 8 | sphere | -98.046 | 9.42 | 1.620041 / 36.26 | surface 8 in the patent |
| 9 | sphere | 71.674 | 16.2 | 1.622992 / 58.16 | surface 9 in the patent |
| 10 | sphere | 128.72 | 4.29 | air | surface 10 in the patent |
| 11 | sphere | 196.215 | 7.49 | 1.581439 / 40.75 | surface 11 in the patent |
| 12 | sphere | 94.612 | 38.39 | 1.755199 / 27.51 | surface 12 in the patent |
| 13 | sphere | -135.284 | 0.1 | air | surface 13 in the patent |
| 14 | sphere | 114.801 | 26.14 | 1.618 / 63.33 | surface 14 in the patent |
| 15 | sphere | -175.679 | 4.2 | 1.639799 / 34.46 | surface 15 in the patent |
| 16 | sphere | 88.288 | 80 | air | surface 16 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 176.5928475 | mirror | stop, flat mirror that can be turned, shown in its middle position, surface 17 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -118.1543089 | mirror | flat mirror that can be turned, shown in its middle position, surface 18 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | -87.8088385 | mirror | surface 19 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | -79.6794538 | mirror | surface 20 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -176.0447998 | mirror | surface 21 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | -1789.4999366 | mirror | surface 22 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 22 | surface 24 | surface 26 | surface 28 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -6.481580E-04 | 2.108350E-04 | 0.00107862 | -0.00288015 |
| x^0 y^2 | -5.300600E-04 | -8.153950E-05 | 0.002706 | -0.00221107 |
| x^2 y^1 | -1.815520E-06 | -3.945610E-06 | 1.312360E-05 | 1.629340E-06 |
| x^0 y^3 | -2.381170E-06 | -9.964780E-06 | -8.889250E-06 | 1.180670E-06 |
| x^4 y^0 | 8.340710E-09 | -2.712650E-08 | -3.521320E-08 | -1.198610E-09 |
| x^2 y^2 | 1.259780E-08 | -3.295840E-08 | -8.942790E-09 | -9.958580E-09 |
| x^0 y^4 | 1.362190E-09 | 4.252200E-08 | -6.874240E-08 | -8.466320E-09 |
| x^4 y^1 | -1.350720E-10 | -4.287890E-10 | -1.042890E-09 | 4.305300E-11 |
| x^2 y^3 | -1.022640E-10 | 5.122750E-11 | 6.708860E-10 | 1.735160E-11 |
| x^0 y^5 | -5.475340E-12 | 2.064500E-11 | 1.503980E-09 | 1.347890E-11 |
| x^6 y^0 | -3.805940E-13 | 3.473480E-12 | -5.967630E-12 | -2.768460E-13 |
| x^4 y^2 | 9.494230E-14 | 5.582170E-12 | -1.393800E-11 | -5.807180E-13 |
| x^2 y^4 | 2.728770E-13 | -2.374910E-13 | -6.524060E-12 | -3.207260E-13 |
| x^0 y^6 | -1.103840E-13 | -7.871510E-14 | -1.958320E-11 | -8.775600E-14 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 17 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 19 | 176.5928475 | 0 | 62.6287884 | 24.690779 | -38.8985751 | decenter first |
| 21 | 0 | 161.3659037 | -96.2120954 | 0 | 0 | decenter first |
| 23 | 0 | 50.6975776 | -174.9994514 | 0 | 0 | decenter first |
| 25 | 0 | -37.1585729 | -174.9920279 | 0 | 0 | decenter first |
| 27 | 0 | 101.6046405 | -160.3885129 | 0 | 0 | decenter first |
| 29 | 0 | -327.8452108 | -166.9917399 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | surfaces 1 to 16, the lens group | 162.978 | mm | 0.65 | printed | text, focal length of the first optical system |
| hx | image height in x | half width of the picture, without its sign, object height x = 7.112 mm | 609.6 | mm | 7 | printed | text, size of the picture |
| hy | full image height in y | without its sign, from one edge of the panel to the other | 914.4 | mm | 10 | printed | text, size of the picture |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the place of the panel. It follows from the text: the lens group forms
  its picture 1000 mm from the middle of the stop. By tracing, the panel then lies 7.95 mm behind
  the front of the glass block of surface 1, so the distance of the object is negative. The block
  was probably put into the table only as extra glass in the way of the light.
- The blur (two times the rms radius) on the 60 inch screen is 1.5 mm at a numerical aperture of
  0.1 and 16 mm at 0.2, from the middle to the corners.
- The mirrors that move the picture stand in the middle position. Turning the two flat mirrors
  moves the picture over the wall.
- The patent writes the free-form surfaces in axes that keep their direction from mirror to
  mirror, so the z axis of every second one points against the light. This follows from the trace:
  with the axes as the text describes them there is no picture, and with these the picture has the
  printed size.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
