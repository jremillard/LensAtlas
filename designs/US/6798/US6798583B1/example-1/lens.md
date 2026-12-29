# Projection lens with freeform prisms, 24.13 mm

- lens: US6798583B1/example-1
- source: US6798583B1
- example: Example 1, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24.13
- half_field_deg: 20.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small projection lens for a mirror chip or a reflecting liquid crystal chip. The light is folded
in plastic or glass prisms with free curved faces. The table runs backwards, from the screen to
the chip. By Olympus, from the patent "Projection optical apparatus".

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
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1200 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter 7.
- Fields, field angle in deg as (x, y): (0, 0), (-9.163, 9.163), (9.163, -9.163), (12.138,
  12.138), (3.078, 20.626), (20.626, 3.078).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 12.44 | 1.4924 / 57.6 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -10.9247998 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.91 | air | surface 3 in the patent |
| 6 | sphere | infinity | -1 | air | stop, surface 4 in the patent |
| 7 | XY polynomial | infinity | -22.5 | 1.4924 / 57.6 | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 17.4556812 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -21.036737 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -1.72 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0068091 | -0.0010594 | -0.0047838 | 0.02589 | 0.0061496 | -0.0058591 | -0.0097353 |
| x^0 y^2 | 0.0089914 | 0.0028085 | 0.015035 | 0.015953 | 0.0071308 | 4.150300E-04 | 0.0095723 |
| x^2 y^1 | -2.472100E-04 | -2.027600E-05 | 0.0010081 | 0.0012005 | 5.226000E-06 | -1.255900E-04 | -5.995000E-04 |
| x^0 y^3 | 6.472200E-05 | 2.957100E-05 | -1.870800E-04 | -1.424900E-04 | 1.836200E-06 | 8.865400E-06 | -1.804300E-04 |
| x^4 y^0 |  | -8.785100E-07 |  |  | -1.144700E-06 | -1.747200E-06 |  |
| x^2 y^2 |  | -8.113300E-07 |  |  | -1.462500E-07 | -3.683800E-06 |  |
| x^0 y^4 |  | 7.324900E-07 |  |  | 5.172600E-07 | 6.812700E-07 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 10.9247998 | 45 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 10 | 0 | -7.2303799 | 45 | 0 | 0 | decenter first |
| 12 | 0 | 8.7137018 | 22.5 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 0 | 0 | -45 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.075 mm (rms diameter).
- Focal length: the patent prints none for this example. 24.13 mm was traced with a ray close to
  the axial ray (in y it is 23.75 mm).
- A face that is used more than once has a row for each pass.
- Fields: from the size of the screen, 730.0 mm x 547.5 mm at 1,200 mm. The chip is 13.61 mm x
  10.21 mm.
- The screen is turned by 45 degrees about the axis against the prism, so the fields are too.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
