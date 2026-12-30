# Laser scanner with two freeform mirrors for a projector

- lens: US6926409B2/example-4
- source: US6926409B2
- example: Example 4, in text.md
- type: laser scanning lens, folded
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A small scanner that paints a picture with a light point on a plate 163 mm x 122 mm. A lens
gathers the light of the source, a tiny mirror moves it, and a pair of mirrors with free curved
faces throws it to the plate. By Olympus, from the patent "Projection viewing system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 2.8 from surface 1.
- Stop: surface 4, diameter 0.4.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1.36 | 1 | 1.5163 / 64.1 | surface 1 in the patent |
| 2 | even asphere | infinity | 2 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -1.4142136 | mirror | stop, scanning mirror, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 1.5556349 | mirror | free-standing mirror, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 205.0609665 | mirror | free-standing mirror, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.14044 | -0.28953 |

| term | surface 6 | surface 8 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0079957 | -0.0095591 |
| x^0 y^2 | -0.015691 | -0.01037 |
| x^2 y^1 | -0.0087517 | -0.0010324 |
| x^0 y^3 | -9.278300E-04 | -2.089400E-04 |
| x^4 y^0 | -8.781700E-04 | -6.641100E-06 |
| x^2 y^2 | -5.771900E-04 | -1.796100E-05 |
| x^0 y^4 | -3.573800E-05 | -2.861200E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -1.4142136 | 90 | 0 | 0 | decenter first |
| 7 | 0 | 1.5556349 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -205.0609665 | -135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the scanned plane, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the image in the table |

## Printed but not compared

- Focal length: the patent prints none.

## Notes

- Object: the light source stands at the origin of the patent's table, 2.8 mm in front of surface
  1.
- Stop: the patent gives no size of the moving mirror and no aperture. 0.4 mm is an assumption;
  the light point is then 2.1 mm wide (rms diameter) in the middle.
- The table has the mirror in its middle position, 45 degrees. The patent moves it by 10.9886
  degrees about x and 13.3719 degrees about y to both sides. The light point is then traced at (0,
  -99) mm for (10.9886, 0) degrees, (0, 91) mm for (-10.9886, 0) degrees, (91, -13) mm for (0,
  13.3719) degrees. The plate is 162.56 mm x 121.92 mm. So the light goes further than the edge of
  the plate here.
- Misprint: the patent gives the scanned plane an angle of 0 degrees, but then the light would run
  along it. 90 degrees is used, so the light meets it head-on.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- The patent prints K = -6.4654 x 10^6 for surface 2. Its radius is infinite, so K changes nothing
  and is left at 0.
