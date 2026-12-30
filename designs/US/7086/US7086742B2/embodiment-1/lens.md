# US7086742B2, embodiment 1: projector whose picture can be moved over the wall

- lens: US7086742B2/embodiment-1
- source: US7086742B2
- example: Embodiment 1, in text.md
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

- Object at a distance of -1.75 from surface 1.
- Stop: surface 18, a flat mirror.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 0), (0, 5.334), (0, -5.334), (7.112, 0), (7.112,
  5.334), (7.112, -5.334).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 44 | 1.755199 / 27.51 | surface 1 in the patent |
| 2 | sphere | infinity | 11.92 | air | surface 2 in the patent |
| 3 | sphere | -45.579 | 10 | 1.618 / 63.33 | surface 3 in the patent |
| 4 | sphere | -36.382 | 1.26 | air | surface 4 in the patent |
| 5 | sphere | 116.297 | 10 | 1.740769 / 27.79 | surface 5 in the patent |
| 6 | sphere | 32.179 | 16.57 | 1.618 / 63.33 | surface 6 in the patent |
| 7 | sphere | -78.222 | 3.86 | air | surface 7 in the patent |
| 8 | sphere | -41.377 | 10 | 1.620041 / 36.26 | surface 8 in the patent |
| 9 | sphere | 38.113 | 11.61 | 1.622992 / 58.16 | surface 9 in the patent |
| 10 | sphere | 79.76 | 3.11 | air | surface 10 in the patent |
| 11 | sphere | 143.753 | 7.92 | 1.581439 / 40.75 | surface 11 in the patent |
| 12 | sphere | 63.597 | 26.52 | 1.755199 / 27.51 | surface 12 in the patent |
| 13 | sphere | -65.092 | 0.1 | air | surface 13 in the patent |
| 14 | sphere | 60.688 | 22.29 | 1.618 / 63.33 | surface 14 in the patent |
| 15 | sphere | -62.65 | 2.4 | 1.639799 / 34.46 | surface 15 in the patent |
| 16 | sphere | 46.288 | 45 | air | surface 16 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 48.7903679 | mirror | stop, flat mirror that can be turned, shown in its middle position, surface 17 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -88.6116974 | mirror | flat mirror that can be turned, shown in its middle position, surface 18 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | -92.7893978 | mirror | surface 19 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | -91.1215036 | mirror | surface 20 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -179.2901335 | mirror | surface 21 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | -1771.5802138 | mirror | surface 22 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 22 | surface 24 | surface 26 | surface 28 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.612520E-04 | -6.208910E-04 | 0.00213068 | -0.00224885 |
| x^0 y^2 | -3.346270E-04 | -6.233510E-04 | 0.00215389 | -0.00197749 |
| x^2 y^1 | -2.767150E-06 | -6.099890E-06 | -1.337320E-06 | 9.417370E-07 |
| x^0 y^3 | -2.237450E-06 | -5.945210E-06 | -3.767100E-06 | 6.739800E-07 |
| x^4 y^0 | 7.101870E-09 | -5.495830E-09 | -1.894750E-08 | -6.955820E-09 |
| x^2 y^2 | 1.735980E-08 | -9.065850E-10 | -4.267030E-08 | -1.419990E-08 |
| x^0 y^4 | 6.708850E-09 | 1.085020E-08 | -2.811730E-08 | -6.606840E-09 |
| x^4 y^1 | -1.419550E-10 | 3.051840E-11 | 1.617730E-09 | 9.102280E-12 |
| x^2 y^3 | -1.615420E-10 | 2.101870E-10 | 2.910230E-09 | 8.358640E-12 |
| x^0 y^5 | -5.791610E-11 | 2.516010E-11 | 8.094170E-10 | 6.996030E-12 |
| x^6 y^0 | -5.853080E-13 | 9.549500E-13 | -1.257340E-11 | -2.275470E-14 |
| x^4 y^2 | 5.953600E-13 | 5.954400E-13 | -2.558000E-11 | 3.169600E-14 |
| x^2 y^4 | 1.366840E-12 | -1.964670E-12 | -1.786560E-11 | 1.055300E-13 |
| x^0 y^6 | -8.848370E-13 | 2.653740E-12 | -1.466500E-11 | -8.975550E-15 |
| x^6 y^1 | 1.538760E-14 | 1.483990E-15 | -1.141630E-13 | 9.967990E-17 |
| x^4 y^3 | 3.208200E-14 | -8.379050E-15 | -1.968870E-13 | 4.230800E-16 |
| x^2 y^5 | 8.115080E-15 | -1.452780E-14 | -3.108240E-13 | -2.864540E-16 |
| x^0 y^7 | 2.289370E-14 | -4.722880E-15 | 4.152870E-13 | 1.804950E-16 |
| x^8 y^0 | 3.536490E-18 | 1.224310E-17 | 5.661140E-16 | -1.584670E-18 |
| x^6 y^2 | -3.057390E-16 | 1.283350E-16 | 1.928870E-15 | -6.555400E-18 |
| x^4 y^4 | -6.696360E-16 | 7.454190E-16 | 7.909150E-16 | -1.153520E-17 |
| x^2 y^6 | -5.526360E-17 | -3.757820E-16 | 8.276490E-15 | -1.006320E-17 |
| x^0 y^8 | -2.319060E-16 | 3.806500E-16 | -1.154600E-14 | 2.298670E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 17 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 19 | 48.7903679 | 0 | 62.6287884 | 24.690779 | -38.8985751 | decenter first |
| 21 | 0 | 121.0214741 | -94.5715186 | 0 | 0 | decenter first |
| 23 | 0 | 57.1810795 | -171.3567212 | 0 | 0 | decenter first |
| 25 | 0 | -38.6843751 | -174.0029791 | 0 | 0 | decenter first |
| 27 | 0 | 99.3889759 | -164.1383299 | 0 | 0 | decenter first |
| 29 | 0 | -413.8627064 | -169.7291729 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | surfaces 1 to 16, the lens group | 82.7432 | mm | 0.33 | printed | text, focal length of the first optical system |
| hx | image height in x | half width of the picture, without its sign, object height x = 7.112 mm | 609.6 | mm | 7 | printed | text, size of the picture |
| hy | full image height in y | without its sign, from one edge of the panel to the other | 914.4 | mm | 10 | printed | text, size of the picture |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the place of the panel. It follows from the text: the lens group forms
  its picture 1000 mm from the middle of the stop. By tracing, the panel then lies 1.75 mm behind
  the front of the glass block of surface 1, so the distance of the object is negative. The block
  was probably put into the table only as extra glass in the way of the light.
- The blur (two times the rms radius) on the 60 inch screen is 5 to 7 mm at the full aperture and
  1 to 2 mm at 0.15, from the middle to the corners.
- The mirrors that move the picture stand in the middle position. Turning the two flat mirrors
  moves the picture over the wall.
- The patent writes the free-form surfaces in axes that keep their direction from mirror to
  mirror, so the z axis of every second one points against the light. This follows from the trace:
  with the axes as the text describes them there is no picture, and with these the picture has the
  printed size.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
