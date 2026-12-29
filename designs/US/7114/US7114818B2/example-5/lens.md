# Folded camera lens with freeform prisms, 4 mm

- lens: US7114818B2/example-5
- source: US7114818B2
- example: Example 5, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4
- half_field_deg: 32.1
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Prisms and mirrors behind and in front of
the stop fold the light flat. By Olympus, from the patent "Optical system, and electronic
equipment that incorporates the same".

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

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 1.27.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.6), (0, -20.6), (26.6, 0), (26.6, 20.6),
  (26.6, -20.6), (-26.6, 0), (-26.6, 20.6), (-26.6, -20.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.495 / 65 | surface 1 in the patent |
| 2 | sphere | infinity | 0.44 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 2.07 | 1.5256 / 56.4 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.6475588 | mirror | mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -0.95 | air | surface 5 in the patent |
| 8 | sphere | infinity | -0.2 | air | stop, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -1.71 | 1.5256 / 56.4 | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 1.3133035 | mirror | mirror inside the prism, surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0.4008589 | air | surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.3 | 1.5163 / 64.1 | surface 10 in the patent |
| 17 | sphere | infinity | 0.62 | air | surface 11 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.042266 | 3.058200E-05 | 0.037482 | -0.076534 | 0.0040645 | 0.021603 |
| x^0 y^2 | -0.044799 | -0.0086401 | 0.11994 | -0.052456 | 0.026032 | 0.058156 |
| x^2 y^1 | 8.720300E-04 | 1.995100E-04 | 4.471900E-04 | 0.0027445 | 0.0012188 | 0.0060968 |
| x^0 y^3 | 0.0070054 | 1.784900E-04 | -0.0039973 | -0.022625 | 1.848400E-04 | 0.022412 |
| x^4 y^0 | -0.0013889 | -1.198900E-05 | -0.0032342 | -0.0054339 | -5.690700E-04 | -0.0037661 |
| x^2 y^2 | -0.0072215 | -5.636700E-05 | 2.831000E-04 | -0.0088405 | -9.990300E-04 | -0.0030283 |
| x^0 y^4 | -0.0058584 | -6.864600E-05 | -0.0020528 | 5.174200E-04 | 4.335300E-04 | 0.008159 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 6 | 0 | 1.6475588 | 45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 0 | 0 | -90 | decenter first |
| 11 | 0 | 0 | -46.1 | 0 | 0 | decenter first |
| 13 | 0 | 1.360968 | -50.27 | 0 | 0 | decenter first |
| 15 | 0 | -0.0145646 | 6.37 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 4.0 | mm | 0.04 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 4.3 | mm | 0.059 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.041 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.006 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
