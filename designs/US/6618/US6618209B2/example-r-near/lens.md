# Folded camera lens with a bendable mirror, 6.1 mm, F/2.82, near focus

- lens: US6618209B2/example-r-near
- source: US6618209B2
- example: Example R, near focus, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- f_number: 2.82
- half_field_deg: 24.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". Only one bendable mirror and
one glass rod. The index of the rod falls from the axis to the edge, which does the work of a
lens. The mirror is flat for far objects and bends for near ones. This is the state "near focus"
of Example R. The other states have folders of their own, because the shape of the mirrors is
different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the light and the tilt of each mirror. The axis is turned by
  twice the tilt at a mirror. The tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴, with r the distance from the axis of the surface in
  front of it.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 95 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 2.163.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.5), (0, -15.5), (20.3, 0), (20.3, 15.5),
  (20.3, -15.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | added plane, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.5355339 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -1 | air | stop, surface 2 in the patent |
| 6 | sphere | infinity | -10.4196 | gradient | surface 3 in the patent |
| 7 | sphere | infinity | -2.7002 | air | surface 4 in the patent |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.0035663 |
| x^0 y^2 | -0.0017743 |
| x^2 y^1 | -2.838600E-04 |
| x^0 y^3 | -2.250900E-04 |
| x^4 y^0 | -1.430200E-05 |
| x^2 y^2 | 8.773600E-05 |
| x^0 y^4 | -1.972900E-05 |
| x^4 y^1 | 1.345000E-06 |
| x^2 y^3 | 1.996800E-05 |
| x^0 y^5 | -1.248600E-06 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| gradient | 0.58756 | 1.7 | -0.0097233 | 4.981800E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 3.5355339 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The mirror is flat for objects far away and bends for near ones. The signs of its coefficients
  count for an axis that points against the incoming light, and so they have the other sign here.
  This was found by tracing: only this way the near object is in focus.
- Surface 1 is a plane in air, added 5 mm in front of the mirror. It gives the direction of the
  axis before the mirror.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.076 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
