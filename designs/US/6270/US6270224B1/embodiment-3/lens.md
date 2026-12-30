# Folded zoom lens with 5 freeform mirrors, 1.7x, 41.6 to 21.6 degrees

- lens: US6270224B1/embodiment-3
- source: US6270224B1
- example: embodiment 3
- type: zoom lens
- elements: 11
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 25.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens that begins with a block with five curved mirrors inside. Two groups of ordinary round
lenses follow, and they move to zoom. The mirrors are tilted and have no axis of symmetry, only a
plane. By Canon, from the patent "Optical system and optical apparatus having the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Aperture: see the table.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.8), (0, -20.8), (15.9, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Rays are aimed at the stop.
- Image: surface 38, plane.

| position | d14 | d25 | d37 | stop diameter | half field y (deg) | half field x (deg) |
|---|---|---|---|---|---|---|
| 1 | -19.02 | -3.9 | -1.4 | 1.89 | 20.8 | 15.9 |
| 2 | -8.04 | -6.12 | -10.16 | 1.75 | 14.2 | 10.8 |
| 3 | -6.5 | -4.1 | -13.72 | 2.01 | 10.8 | 8.1 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are steps along Z between planes without tilt, worked out from the shifts that the patent prints. For the other positions use the fields (0, 14.2), (0, -14.2), (10.8, 0) and (0, 10.8), (0, -10.8), (8.1, 0).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -9.434 | 9 | 1.64769 / 33.8 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -11.0975584 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 9.3771088 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -9.9728674 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 9.523613 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -7.7334306 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -14.108 | 0 | air | surface 7 in the patent |
| 14 | sphere | infinity | d14 | air | plane without tilt, only for the zoom space |
| 15 | sphere | 90.428 | -1.83 | 1.48749 / 70.21 | surface 8 in the patent |
| 16 | sphere | 23.555 | -0.57 | air | surface 9 in the patent |
| 17 | sphere | -22.741 | -2.16 | 1.60311 / 60.66 | surface 10 in the patent |
| 18 | sphere | -63.71 | -0.7 | air | surface 11 in the patent |
| 19 | sphere | -42.543 | -2.55 | 1.62041 / 60.27 | surface 12 in the patent |
| 20 | sphere | 11.098 | -0.78 | air | surface 13 in the patent |
| 21 | sphere | -8.151 | -2.21 | 1.641 / 56.92 | surface 14 in the patent |
| 22 | sphere | 16.437 | -0.13 | air | surface 15 in the patent |
| 23 | sphere | 10.084 | -0.83 | 1.71736 / 29.51 | surface 16 in the patent |
| 24 | sphere | -7.855 | 0 | air | surface 17 in the patent |
| 25 | sphere | infinity | d25 | air | plane without tilt, only for the zoom space |
| 26 | sphere | infinity | -4.55 | air | stop, surface 18 in the patent |
| 27 | sphere | -40.482 | -1.02 | 1.58913 / 61.18 | surface 19 in the patent |
| 28 | sphere | 37.426 | -0.62 | air | surface 20 in the patent |
| 29 | sphere | -26.352 | -0.93 | 1.56384 / 60.69 | surface 21 in the patent |
| 30 | sphere | 28.292 | -0.21 | air | surface 22 in the patent |
| 31 | sphere | -9.701 | -2.28 | 1.60311 / 60.66 | surface 23 in the patent |
| 32 | sphere | 14.234 | -0.11 | air | surface 24 in the patent |
| 33 | sphere | 13.022 | -3.02 | 1.7552 / 27.51 | surface 25 in the patent |
| 34 | sphere | -195.39 | -0.27 | air | surface 26 in the patent |
| 35 | sphere | -6.326 | -0.53 | 1.65446 / 33.62 | surface 27 in the patent |
| 36 | sphere | -5.283 | 0 | air | surface 28 in the patent |
| 37 | sphere | infinity | d37 | air | plane without tilt, only for the zoom space |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0339011 | -0.0339849 | -0.027211 | -0.0121332 | -0.0209295 |
| x^0 y^2 | -0.0297564 | -0.0372681 | -0.0220596 | -0.00395617 | -0.0161574 |
| x^2 y^1 | -1.725390E-04 | 0.00514223 | 2.061320E-04 | 5.943310E-04 | -2.597070E-04 |
| x^0 y^3 | 2.764910E-06 | 0.00164032 | 2.931520E-04 | 6.601130E-04 | 1.134510E-05 |
| x^4 y^0 | 4.548060E-06 | 0.00577577 | -4.150670E-05 | -1.289790E-04 | -4.201870E-05 |
| x^2 y^2 | -3.491530E-05 | 0.00142512 | -1.092910E-04 | -2.793800E-04 | -5.925320E-05 |
| x^0 y^4 | -1.400760E-05 | 0.00264464 | -3.186080E-05 | -1.019520E-04 | -2.688690E-05 |
| x^4 y^1 | -2.226680E-08 | 0.00402124 | 1.398030E-06 | 3.235270E-05 | 5.113840E-06 |
| x^2 y^3 | 1.756060E-06 | -0.00318296 | -1.196500E-06 | 4.964330E-05 | 8.683140E-06 |
| x^0 y^5 | 3.122370E-07 | 5.023660E-04 | -2.583620E-06 | 1.493200E-05 | 2.157160E-06 |
| x^6 y^0 | -1.049430E-06 | -6.858530E-03 | -3.276290E-07 | -1.340010E-06 | 3.401000E-07 |
| x^4 y^2 | -1.080820E-06 | -0.00168283 | 2.621350E-06 | -1.679390E-06 | 1.143620E-06 |
| x^2 y^4 | -6.512980E-07 | 1.156000E-06 | 1.462090E-06 | -7.733490E-06 | -9.773880E-08 |
| x^0 y^6 | -2.045040E-07 | -0.00122075 | -4.965750E-07 | -2.370060E-06 | 7.705330E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -17.78 | 0 | 0 | decenter first |
| 4 | 0 | -3.5613198 | 15.33 | 0 | 0 | decenter first |
| 6 | 0 | -6.1164393 | 13.26 | 0 | 0 | decenter first |
| 8 | 0 | -3.5942198 | 7.16 | 0 | 0 | decenter first |
| 10 | 0 | -4.858806 | 4.52 | 0 | 0 | decenter first |
| 12 | 0 | -3.2017106 | -22.49 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | position 1, fields (0, 20.8) and (0, -20.8) | 1.777 | mm | 0.089 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | position 1, field (15.9, 0) | 1.333 | mm | 0.067 | printed | head of the table |
| y2 | half of the picture along y, half the distance between the y of the two middle rays | position 2, fields (0, 14.2) and (0, -14.2) | 1.777 | mm | 0.089 | printed | head of the table |
| x2 | half of the picture along x, x of the middle ray | position 2, field (10.8, 0) | 1.333 | mm | 0.067 | printed | head of the table |
| y3 | half of the picture along y, half the distance between the y of the two middle rays | position 3, fields (0, 10.8) and (0, -10.8) | 1.777 | mm | 0.089 | printed | head of the table |
| x3 | half of the picture along x, x of the middle ray | position 3, field (8.1, 0) | 1.333 | mm | 0.067 | printed | head of the table |

## Printed but not compared

- F-number nearly 3.5, the same at all positions.
- Curves of the lateral aberrations in figures of the patent.

## Notes

- At the wide end the start height of a ray must be searched in small steps of the angle, or the
  search leaves the surfaces. Then all printed fields reach the image.
- Check: rays were traced through the stop to the image. In the three positions they meet within
  0.022 to 0.047, 0.002 to 0.019, 0.018 to
  0.034 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
| f1 | focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | position 1, ray close to the axis, in x | 4.67 | mm | 0.05 | printed | text |
| f3 | focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | position 3, ray close to the axis, in x | 9.27 | mm | 0.09 | printed | text |
