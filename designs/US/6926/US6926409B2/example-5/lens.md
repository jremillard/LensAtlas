# Laser scanner with a freeform prism for a projector

- lens: US6926409B2/example-5
- source: US6926409B2
- example: Example 5, in text.md
- type: laser scanning lens, folded
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A small scanner that paints a picture with a light point on a plate 163 mm x 122 mm. A lens
gathers the light of the source, a tiny mirror moves it, and a small prism with free curved faces
throws it to the plate. By Olympus, from the patent "Projection viewing system".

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
- Stop: surface 4, diameter 0.1.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -4.6344 | 1 | 1.5163 / 64.1 | surface 1 in the patent |
| 2 | even asphere | -1.06 | 2 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -0.7071068 | mirror | stop, scanning mirror, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -5 | 1.5163 / 64.1 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 2.6131259 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -3.6955181 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 281.06 | air | surface 7 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.54859 | 0.022734 | 0.0052264 |

| term | surface 8 | surface 10 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.073742 | 0.25914 |
| x^0 y^2 | -0.13926 | -0.014332 |
| x^2 y^1 | -0.012695 | -0.01131 |
| x^0 y^3 | 0.0013989 | -2.960500E-04 |
| x^4 y^0 | -0.011007 | 3.432800E-04 |
| x^2 y^2 | -0.064887 | -0.029433 |
| x^0 y^4 | -0.0072394 | -2.003400E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -0.7071068 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 9 | 0 | 1.0823922 | -45 | 0 | 0 | decenter first |
| 11 | 0 | -1.5307337 | 157.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the scanned plane, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the image in the table |

## Printed but not compared

- Focal length: the patent prints none.

## Notes

- Object: the light source stands at the origin of the patent's table, 2.8 mm in front of surface
  1.
- Stop: the patent gives no size of the moving mirror and no aperture. 0.1 mm is an assumption;
  the light point is then 1.6 mm wide (rms diameter) in the middle.
- The table has the mirror in its middle position, 45 degrees. The patent moves it by 1.5924
  degrees about x and 0.6945 degrees about y to both sides. The light point is then traced at (0,
  57) mm for (1.5924, 0) degrees, (0, -62) mm for (-1.5924, 0) degrees, (83, 3) mm for (0, 0.6945)
  degrees. The plate is 162.56 mm x 121.92 mm. This fits the plate.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
