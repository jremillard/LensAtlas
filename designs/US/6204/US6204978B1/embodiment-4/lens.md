# Three freeform mirrors in air, 20 x 15 degrees

- lens: US6204978B1/embodiment-4
- source: US6204978B1
- example: embodiment 4
- type: camera lens, folded
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 12.2
- wavelength_um: 0.58756
- reading: AI

## Description

A lens only from three curved mirrors in air. There is no color error. All mirrors are tilted and
have no axis of symmetry, only a plane. Together the picture is sharp in all directions, although
each mirror alone bends light more strongly in one direction than in the other. By Canon, from the
patent "Optical system".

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
- Stop: surface 1, diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.8), (0, -9.8), (7.4, 0), (7.4, 9.8), (7.4,
  -9.8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -8.660127 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 8.660254 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -8.7620885 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0141953 | 0.0577367 | -0.0718618 |
| x^0 y^2 | -0.032818 | 0.0432978 | -0.0317249 |
| x^2 y^1 | -2.955540E-06 | 3.302040E-04 | -1.501380E-04 |
| x^0 y^3 | 0.00112731 | 0.00301943 | 1.176810E-04 |
| x^4 y^0 | -8.499250E-05 | -4.856260E-04 | -2.632450E-04 |
| x^2 y^2 | -4.808400E-04 | 0.00171546 | -3.876890E-05 |
| x^0 y^4 | -1.289250E-04 | 5.016260E-04 | -3.258260E-05 |
| x^4 y^1 | 1.991100E-05 | -2.896160E-04 | 7.193470E-05 |
| x^2 y^3 | 2.862820E-05 | 1.969540E-04 | 1.369270E-05 |
| x^0 y^5 | 2.368250E-05 | 7.554460E-05 | 1.114790E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 4 | 0 | -4.99978 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -5 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -5.0563825 | -30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.021 to 0.037 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
