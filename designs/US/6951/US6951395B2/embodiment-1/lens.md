# US6951395B2, embodiment 1: six free-form mirrors for a slanted screen

- lens: US6951395B2/embodiment-1
- source: US6951395B2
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

Six free-form mirrors throw the picture of a panel (12.4 mm x 22.1 mm) onto a screen of 498 mm x
885 mm that is turned by 40 degrees to the light. The stop is on the second mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each mirror as Y, Z and an angle in the plane of the drawing. The
  shifts, tilts and distances here were calculated from these numbers. Surface 1 is a plane in air
  at right angles to z, added to have axes parallel to the panel.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 75.95 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.08.
- Fields, object height in mm as (x, y): (0, 0), (0, 6.2), (0, -6.2), (11.05, 0), (11.05, 6.2),
  (11.05, -6.2).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -1.1538512 | air | plane parallel to the panel, not in the patent, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -55.74 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 58.4642453 | mirror | stop, surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -65.2856631 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 57.7100412 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -99.4790512 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 906.3343897 | mirror | surface 6 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00470776 | -0.00378075 | -0.00463587 | -0.0086103 | -0.00583334 | -0.00217105 |
| x^0 y^2 | -0.00385514 | -0.00242541 | -0.00422738 | -0.00325274 | -0.00507944 | -7.975560E-04 |
| x^2 y^1 | 7.634150E-06 | 5.404370E-05 | 3.107840E-06 | -8.033440E-05 | -5.252820E-06 | 8.842460E-05 |
| x^0 y^3 | -6.014770E-06 | 3.263010E-05 | 4.785090E-06 | -4.953580E-05 | -2.069640E-05 | 1.672230E-05 |
| x^4 y^0 | -1.651680E-07 | -2.853990E-07 | -6.969030E-08 | 2.924250E-06 | -1.470130E-07 | 1.623080E-06 |
| x^2 y^2 | -6.487430E-07 | -1.627250E-06 | -1.665090E-07 | 2.096530E-06 | -5.920650E-08 | -9.855710E-07 |
| x^0 y^4 | -9.293360E-07 | -2.240730E-06 | -2.123460E-07 | -1.238220E-06 | 2.213600E-07 | -3.294180E-07 |
| x^4 y^1 | -6.267180E-09 | -3.099640E-08 | 6.597040E-10 | 8.981380E-08 | -2.789520E-09 | -1.121410E-07 |
| x^2 y^3 | -1.669770E-08 | -3.442830E-08 | -2.424110E-09 | 5.065690E-08 | -6.042960E-09 | 4.148150E-08 |
| x^0 y^5 | 5.444060E-09 | 1.829120E-08 | -2.106130E-09 | -2.168400E-07 | 5.298590E-09 | -3.245740E-09 |
| x^6 y^0 | -7.126930E-11 | -6.478780E-10 | 7.526290E-11 | -2.942890E-09 | 3.560410E-13 | 1.270420E-09 |
| x^4 y^2 | -3.909240E-10 | -1.475620E-09 | -4.880190E-11 | 1.839790E-09 | 2.578780E-11 | 3.543990E-10 |
| x^2 y^4 | -3.918760E-10 | 1.972370E-09 | 7.638100E-12 | 3.779270E-10 | 2.337180E-11 | -5.469390E-10 |
| x^0 y^6 | 2.250850E-10 | -4.013680E-10 | 8.313380E-12 | 6.553910E-10 | -8.290960E-13 | -2.557830E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -13.1885791 | 20.8763767 | 0 | 0 | decenter first |
| 4 | 0 | 10.71 | -14.13 | 0 | 0 | decenter first |
| 6 | 0 | 27.2623865 | -10 | 0 | 0 | decenter first |
| 8 | 0 | 17.4873668 | -17 | 0 | 0 | decenter first |
| 10 | 0 | 36.058675 | -6.27 | 0 | 0 | decenter first |
| 12 | 0 | 47.935281 | 0.72 | 0 | 0 | decenter first |
| 14 | 0 | 422.5524231 | 15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 11.05 mm | 442.5 | mm | 2 | printed | text, size of the screen |
| hy | full image height in y | from object height y = -6.2 mm to 6.2 mm | 498 | mm | 11 | printed | text, size of the screen |
| m | magnification | y direction, whole panel | 40 |  | 0.8 | printed | text, magnification in the oblique direction |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print where the panel is. Its distance (75.95 mm from the first mirror) and
  its tilt (10.0 degrees to the middle ray) were found by tracing. With them the blur is 0.2 to
  0.6 mm on the screen, from corner to corner; with a panel at right angles to the middle ray the
  upper and lower edge would be blurred by 5 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
