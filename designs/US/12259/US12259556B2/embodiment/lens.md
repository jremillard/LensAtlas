# Freeform light guide with 5 lenses for a headset, 35 deg field

- lens: US12259556B2/embodiment
- source: US12259556B2
- example: embodiment, tables 1 to 4
- type: headset eyepiece
- elements: 6
- surfaces: freeform XY polynomial, even asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of see-through glasses, by Coretronic, from the patent "Head-mounted display". Traced
from the eye to the display, the light enters a curved plastic light guide, is reflected five times
on its way sideways, makes an intermediate picture inside, and leaves at the end. Five lenses, one
of them shifted sideways, then make the picture on the tilted display. Three faces of the light
guide are XY polynomials up to order 10. The others are spheres of the same radius, so the wearer
sees the world undistorted.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 1, diameter 8.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.787), (0, -8.787), (7.683, 0), (15.366, 0),
  (15.366, 8.787), (15.366, -8.787).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18 | air | stop, the pupil of the eye |
| 2 | sphere | -100.000 | 4.60821 | 1.53113 / 55.753 | into the light guide |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | -33.388 | 0 | mirror | reflection, the see-through mirror |
| 5 | coordinate break |  | -4.60821 |  |  |
| 6 | sphere | -100.000 | 7.5 | mirror | total reflection |
| 7 | sphere | -100.000 | -7.5 | mirror | total reflection |
| 8 | sphere | -100.000 | 2.8818 | mirror | total reflection |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | mirror | reflection |
| 11 | coordinate break |  | -3.76419 |  |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | 10.687 | -2.04036 | air | out of the light guide |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | -12.202 | -6.90145 | 1.6422 / 22.4084 |  |
| 16 | even asphere | -12.961 | -1.57224 | air |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | -7.153 | -4 | 1.6422 / 22.4084 |  |
| 19 | sphere | -4.754 | -2.41857 | air |  |
| 20 | sphere | 8.158 | -2 | 1.84666 / 23.7775 |  |
| 21 | sphere | -9.391 | -6.17428 | 1.72409 / 52.065 |  |
| 22 | sphere | 9.984 | -0.1 | air |  |
| 23 | even asphere | -22.128 | -10.4554 | 1.53113 / 55.753 |  |
| 24 | even asphere | 10.061 | -18.0517 | air |  |
| 25 | sphere | infinity | -1 | air | plane 106 of the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | -0.55 | 1.51 / 62.999 | cover glass |
| 28 | sphere | infinity | -0.303 | air |  |
| 29 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.6898 | -1.47E-05 | -3.72E-07 | 1.35E-10 |
| 16 | 0.380302 | 1.24E-05 | -1.36E-06 | 4.94E-09 |
| 18 | -0.9977 | -9.20E-05 | 0 | 0 |
| 23 | 3.167479 | 0.000172 | 3.52E-07 | 0 |
| 24 | -0.41374 | -2.00E-05 | 8.07E-08 | 0 |

| term | surface 4 | surface 10 | surface 13 |
|---|---|---|---|
| K | -1 | -1 | -1 |
| x^0 y^1 | 4.68E-01 | 7.23E-02 | 4.22E-01 |
| x^2 y^0 | 3.22E-03 | 7.80E-05 | -1.45E-02 |
| x^0 y^2 | 4.52E-04 | -1.79E-03 | -1.92E-02 |
| x^2 y^1 | 1.38E-04 | -8.57E-05 | 2.10E-04 |
| x^0 y^3 | 2.02E-04 | -2.72E-05 | 6.20E-04 |
| x^4 y^0 | -1.88E-06 | -7.71E-06 | 5.04E-05 |
| x^2 y^2 | -6.99E-06 | -1.07E-05 | -1.02E-04 |
| x^0 y^4 | -8.31E-06 | 2.15E-06 | 5.64E-05 |
| x^4 y^1 | 2.82E-09 |  | -8.76E-06 |
| x^2 y^3 | 2.75E-07 |  | -1.86E-05 |
| x^0 y^5 | 3.21E-07 |  | 8.80E-06 |
| x^6 y^0 | 4.70E-10 |  | -1.51E-07 |
| x^4 y^2 | -2.89E-08 |  | -2.64E-07 |
| x^2 y^4 | -4.36E-08 |  | -9.73E-07 |
| x^0 y^6 | -2.18E-08 |  | 1.23E-06 |
| x^6 y^1 | 5.91E-10 |  | -1.02E-09 |
| x^4 y^3 | 1.98E-09 |  | -6.07E-08 |
| x^2 y^5 | -2.34E-09 |  | -9.56E-08 |
| x^0 y^7 | -4.92E-10 |  | 7.04E-08 |
| x^8 y^0 | 1.08E-10 |  | 8.17E-10 |
| x^6 y^2 | 7.70E-10 |  | -1.85E-09 |
| x^4 y^4 | 8.09E-10 |  | -4.42E-09 |
| x^2 y^6 | 8.87E-10 |  | -3.32E-09 |
| x^0 y^8 | 1.74E-10 |  | 1.76E-09 |
| x^8 y^1 | -1.94E-12 |  |  |
| x^6 y^3 | -2.88E-11 |  |  |
| x^4 y^5 | -4.35E-12 |  |  |
| x^2 y^7 | 5.55E-11 |  |  |
| x^0 y^9 | 2.39E-11 |  |  |
| x^10 y^0 | -7.50E-13 |  |  |
| x^8 y^2 | -5.16E-12 |  |  |
| x^6 y^4 | -6.83E-12 |  |  |
| x^4 y^6 | -6.40E-12 |  |  |
| x^2 y^8 | -8.97E-12 |  |  |
| x^0 y^10 | -2.29E-12 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -0.0747014 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 0.0747014 | 0 | 0 | tilts first |
| 9 | 0 | 35.0884 | -25.5492 | 0 | 0 | decenter first |
| 11 | 0 | -35.0884 | 25.5492 | 0 | 0 | tilts first |
| 12 | 0 | 42.5719 | 29.5515 | 0 | 0 | decenter first |
| 14 | 0 | -2.21214 | -13.5515 | 0 | 0 | decenter first |
| 17 | 0 | -3.2 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 0 | 14.294 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | chief ray height at the image, x | field (15.366, 0) | -4.33 | mm | 0.06 | plot | read from a plot, FIG. 4 |
| hy | chief ray height at the image, y | field (0, 8.787) | -2.4 | mm | 0.06 | plot | read from a plot, FIG. 4 |

## Printed but not compared

- Distortion at the top and bottom of the picture: 0.461% and -1.837%.
- MTF above 0.5 at 50 lp/mm for 450 to 650 nm, and FIG. 3.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With all the choices below, the picture is sharp to 0.002 mm for a pupil of 4 mm if the
  virtual picture lies 1000 mm in front of the eye, in every field. For light from infinity, as in
  this file, the best focus is 0.25 mm further back and the RMS blur is 0.04 to 0.05 mm for a pupil
  of 8 mm. The patent does not print the distance of the virtual picture, but 1000 mm fits so well
  that the design was surely made for it.
- Table 2 of the patent has its rows shifted: the row K repeats the radii, the row a4 holds the
  conic constants, a6 holds A4, a8 holds A6 and a10 holds A8. They are moved back here. As printed,
  there is no picture.
- The names of the surfaces are those of the patent in the order of its table 1: 67, 66, 65, 64, 63,
  62, 61, 16, 15, 26, 25, 36, 46, 45, 56, 55, 106, 105 and the display.
- Table 4 gives shifts and tilts. Those of 66 and 62 hold for that surface alone, in the axes of the
  pupil. That of 61 is in the same axes and also moves everything after it. Those of 16, 26 and 105
  are relative to the surface before. A positive angle of the patent turns the axis towards +y, so
  the signs are reversed here.
- In table 1 the glass of the cover stands in the row of its second surface, 105. It is used there,
  so the cover is 0.55 mm thick and 0.303 mm in front of the display.
- The size of the pupil is not printed. In FIG. 1 it is about 8 mm. In the corner (15.366, 8.787) a
  few rays at the edge of this pupil go astray.
