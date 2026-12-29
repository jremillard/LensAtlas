# Spectral line camera with 4 freeform mirrors and a grating, 400 to 1000 nm, comparative example

- lens: US11788958B2/comparative-example-2
- source: US11788958B2
- example: comparative example 2, tables 5, 8 and 7
- type: spectrometer
- elements: 4
- surfaces: biconic with XY polynomial, grating, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- wavelength_um: 0.4 to 1
- reading: AI

## Description

A camera that takes one line of a scene, 300 mm wide at a distance of 300 mm, and spreads each of
its points into a spectrum from 400 to 1000 nm. Moving the scene gives a picture with a full
spectrum in every point. By Canon, from the patent "Optical system, imaging apparatus including
optical system, and imaging system". All four optical surfaces are freeform mirrors. The first two
form a line image on a slit, in one direction only. The third mirror carries a grating, and the
fourth forms the picture on the sensor. This is the comparative example of the patent. It differs
from `example-2` in the third and fourth mirror and in the even spacing of the grating, and its
sharpness changes more with the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- The axes of the patent are renamed. Its X (along the light) is z here, its Y (along the line that
  is scanned) is x, and its Z (the direction of the colors) is y. On each surface, its x, y and z
  are z, x and y here.
- Surface: z = (x²/Rx) / (1 + sqrt(1 - (1+Kx) (x/Rx)²)) + the sum of the coefficients times x^i y^j.
  The patent writes R_y, K_y and B_n for Rx, Kx and x^n, and M_jk for x^j y^k. Its base radius r in
  the other direction is 0, which it defines as "no such term", so Ry is infinite and K_z does
  nothing. In the patent the second part has the symbol "*" before the sum. It is read as a plus.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each surface has a place of its own: the patent prints X, Z and the angle of its normal. It is
  shifted and turned, and then the axes go back. The normal of each mirror points to the side of the
  light. So the tilt is the printed angle with the opposite sign, and the thickness is the
  difference of two printed X values.
- Grating on surface 14: it adds the optical path φ(y) = C1 y + C2 y² + C3 y³ in mm at the design
  wavelength of 0.542 um, first order, with y in the axes of the surface. At another wavelength λ
  the path is φ λ / 0.542. So the grating has 116.81 lines per mm in the middle. The light leaves
  towards +y of that surface.

## System

- Object at a distance of 300 from surface 2, the diaphragm. The object is a line on the z axis,
  along x.
- Stop in y: surface 2, a rectangular opening with full widths of 35.2 in x and 3.6 in y. Its middle
  is at y = -1.7. In x it is wider than the light.
- Stop in x: surface 11, a slit with full widths of 3.6 in x and 0.05 in the other direction. The
  middle rays of all points of the line cross it at x = 0.
- Fields, object height in mm as (x, y): (0, 0), (75, 0), (105, 0), (150, 0).
- Wavelengths: 0.4, 0.542, 0.7, 1 um. The main one is 0.7 um.
- Image: the last surface, plane. The sensor measures 7.2 in x and 5.4 in y, and its middle is at y
  = 41.900.

Grating:

| surface | C1 | C2 | C3 |
|---|---|---|---|
| 14 | 6.331E-02 | 0 | 0 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0 | air | diaphragm, rectangular opening, stop in y |
| 3 | coordinate break |  | 15.458 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: infinity, x: -3.093E+02 | 0 | mirror | reflection surface 1 |
| 6 | coordinate break |  | -6.928 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: infinity, x: -3.868E+01 | 0 | mirror | reflection surface 2 |
| 9 | coordinate break |  | 0.394 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0 | air | light shielding member with a slit, stop in x |
| 12 | coordinate break |  | 1.134 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: infinity, x: 6.554E+01 | 0 | mirror | reflection surface 3, with the grating |
| 15 | coordinate break |  | -9.723 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: infinity, x: 1.600E+02 | 0 | mirror | reflection surface 4 |
| 18 | coordinate break |  | 25.847 |  |  |
| 19 | sphere | infinity |  |  | image, the sensor |

| term | surface 5 | surface 8 | surface 14 | surface 17 |
|---|---|---|---|---|
| Kx | -1.000E+00 | -1.000E+00 | -1.000E+00 | -1.000E+00 |
| Ky | 0 | 0 | 0 | 0 |
| x^0 y^2 | 1.741E-03 | 1.155E-02 | 8.752E-03 | 3.234E-03 |
| x^2 y^1 | 1.398E-04 | 2.471E-04 | -1.632E-05 | -7.584E-05 |
| x^0 y^3 | -1.283E-05 | 1.259E-04 | 1.370E-05 | -3.088E-05 |
| x^4 y^0 | 8.067E-06 | -1.590E-05 | 5.840E-07 | -8.601E-07 |
| x^2 y^2 | 2.824E-05 | -5.717E-05 | 1.120E-06 | 1.186E-06 |
| x^0 y^4 | 1.214E-04 | -1.906E-04 | 6.180E-07 | 1.353E-06 |
| x^4 y^1 | 6.002E-07 | 2.947E-06 | -1.121E-08 | 7.866E-09 |
| x^2 y^3 | 1.542E-06 | 1.055E-05 | 0 | -1.564E-08 |
| x^6 y^0 | -5.811E-11 | -3.260E-07 | -1.134E-11 | 4.309E-10 |
| x^4 y^2 | -1.558E-08 | 3.920E-08 | -3.108E-10 | 3.801E-09 |
| x^2 y^4 | 1.459E-07 | -2.301E-06 | 0 | 5.803E-10 |
| x^4 y^3 | -1.167E-08 | 1.254E-07 | 0 | -1.896E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.700 | 0 | 0 | 0 | decenter first |
| 3 | 0 | 1.700 | 0 | 0 | 0 | tilts first |
| 4 | 0 | -1.751 | 157.83 | 0 | 0 | decenter first |
| 6 | 0 | 1.751 | -157.83 | 0 | 0 | tilts first |
| 7 | 0 | -8.684 | -66.71 | 0 | 0 | decenter first |
| 9 | 0 | 8.684 | 66.71 | 0 | 0 | tilts first |
| 10 | 0 | 9.900 | -90 | 0 | 0 | decenter first |
| 12 | 0 | -9.900 | 90 | 0 | 0 | tilts first |
| 13 | 0 | 59.684 | 107.49 | 0 | 0 | decenter first |
| 15 | 0 | -59.684 | -107.49 | 0 | 0 | tilts first |
| 16 | 0 | 42.054 | -30.40 | 0 | 0 | decenter first |
| 18 | 0 | -42.054 | 30.40 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d1 | length of the middle ray from the diaphragm to the mirror 1 | object (0, 0), 0.7 um | 15.473 | mm | 0.01 | printed | table 5, d' |
| d2 | length of the middle ray from the mirror 1 to the mirror 2 | object (0, 0), 0.7 um | 9.797 | mm | 0.01 | printed | table 5, d' |
| d3 | length of the middle ray from the mirror 2 to the slit | object (0, 0), 0.7 um | 18.578 | mm | 0.01 | printed | table 5, d' |
| d4 | length of the middle ray from the slit to the mirror 3 | object (0, 0), 0.7 um | 49.794 | mm | 0.01 | printed | table 5, d' |
| d5 | length of the middle ray from the mirror 3 to the mirror 4 | object (0, 0), 0.7 um | 20.144 | mm | 0.01 | printed | table 5, d' |
| ang | angle of the middle ray in the object space | object (150, 0) | 24.17 | deg | 0.05 | printed | text, angle of view of the example, which has the same first two mirrors |
| band | width of the image from 400 to 1000 nm | object (0, 0) | 2.7 | mm | 0.05 | printed | text |

## Printed but not compared

- The composite focal lengths of the two pairs of mirrors, where the text gives them, and the radii
  at the points where the middle ray meets the mirrors: see text.md.
- The contrast (MTF) and the depth of focus: only as curves in figures.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The rays of one point and one color meet the sensor within 16 um (rms) in x and 25 um in
  y, at all fields and colors. The coefficients have only four digits. The pixels asked for are
  about 18 um (27.8 line pairs per mm).
- The place of the object in y is not printed. At y = 0 the middle ray through the middle of the
  diaphragm has the printed lengths d' to 0.004 mm on every section, hits the slit in its middle,
  and 700 nm falls on the middle of the sensor within 0.02 mm. At y = -1.7, the height of the
  diaphragm, the ray misses the slit.
- The widths of the sensor image: x from 0 to 3.557 mm for half of the line. The angle of the edge
  of the field comes out as 24.18 deg.
- The glass plates in front of the diaphragm and the sensor and the filter are left out. The patent
  says that they do not contribute to the image and does not name their glass.
- A ray that starts far from the right path can meet the formula of the second mirror outside the
  used part and go astray. In x the search should start from the middle of the slit: the rays of the
  edge of the line pass the diaphragm about 15 mm beside its middle.
- The table prints the place Z of the second mirror as 8.684. It must be -8.684: only with the minus
  sign do the angles of the mirrors, the printed distances and the slit fit.
- Tables 5 and 7 belong to this design too, as the text says.
