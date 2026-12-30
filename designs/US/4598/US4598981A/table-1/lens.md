# US4598981A: wide-angle telescope of three mirrors with a free light path

- lens: US4598981A/table-1
- source: US4598981A
- example: Table I, in text.md
- type: mirror telescope
- elements: 3
- surfaces: sphere, conic, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 37.754
- f_number: 4.02
- wavelength_um: 0.58756
- reading: AI

## Description

Three mirrors on one axis, of which only pieces beside the axis are used, so that no mirror stands
in the light: a convex spherical mirror, a concave ellipsoid and a concave spherical mirror. The
stop lies between the second and the third. The telescope sees a field of 20 by 30 degrees, for
sky and earth observation from space.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The mirrors share one axis. The stop is turned about its middle; the detector and the plane of
  the filter in front of it are shifted and turned. Surface numbers of the patent are in the
  remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 4, diameter 20.
- Fields, field angle in deg as (x, y): (0, -42), (0, -32), (0, -52), (15, -42), (15, -32), (15,
  -52).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 90 | -76.90554 | mirror | primary mirror, surface 7 in the patent |
| 2 | conic | 180 | 86.90554 | mirror | secondary mirror, surface 8 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | 41.6273833 | air | stop, surface 10 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -180 | -59.687 | mirror | tertiary mirror, surface 12 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -4 | air | front of the filter, surface 13 in the patent |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.729057 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -20.2488 | 0 | 0 | decenter first |
| 5 | 0 | -15.356162 | 20.2488 | 0 | 0 | decenter first |
| 7 | 0 | -27.2112 | 2.6951 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | near the axis of the mirrors | 37.754 | mm | 0.15 | printed | table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table is in cm; all lengths here are in mm.
- The middle of the field lies 42 degrees beside the common axis of the mirrors; the table gives
  this angle by the tilt of the baffle. With this angle the middle of the picture lands 0.1 mm
  from the middle of the detector.
- The patent gives no sign rule for the tilts. The signs are taken as printed. A detector tilted
  the other way would be as sharp: the blur is 0.07 to 0.26 mm in both cases.
- The flat surfaces 1 to 6 of the table (baffle) and surface 9 (a plane in air) do nothing and are
  left out. The filter in front of the detector is printed as air.
- The focal length is that of the whole mirrors near their axis.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
