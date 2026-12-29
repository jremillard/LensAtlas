# Folded camera lens with freeform prisms, 4 mm

- lens: US7114818B2/example-6
- source: US7114818B2
- example: Example 6, in text.md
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
- Stop: surface 11.
- Entrance pupil diameter 1.27.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.6), (0, -20.6), (26.6, 0), (26.6, 20.6),
  (26.6, -20.6), (-26.6, 0), (-26.6, 20.6), (-26.6, -20.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.495 / 65 | surface 1 in the patent |
| 2 | sphere | infinity | 0.21 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 5.6 | 1.6069 / 27 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -3.9494753 | mirror | mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.3215116 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.21 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -0.1 | air | stop, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 5.82 | 1.5256 / 56.4 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -4.0682306 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 4.7859454 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 2.6998436 | air | surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.3 | 1.5163 / 64.1 | surface 12 in the patent |
| 22 | sphere | infinity | 0.63 | air | surface 13 in the patent |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.016091 | 0.012306 | -0.018468 | -4.631300E-04 | 0.017539 | -0.014471 | 0.015531 | 0.049833 |
| x^0 y^2 | 0.017007 | 0.04421 | 0.017145 | 0.0047743 | 0.024793 | -0.017526 | 0.011525 | 0.033573 |
| x^2 y^1 | 8.557800E-05 | -3.346800E-04 | -1.967000E-04 | -8.636100E-04 | 1.810200E-04 | -1.308900E-04 | -5.979700E-04 | -0.0022342 |
| x^0 y^3 | 5.645900E-05 | -0.0023918 | -0.0012147 | -2.660600E-04 | 0.003383 | 4.375100E-04 | -1.499800E-06 | 1.114900E-04 |
| x^4 y^0 | 2.181600E-05 | 3.204800E-05 | -1.046200E-04 |  | -4.771200E-05 | -9.231600E-06 | 1.385600E-06 | 3.666400E-04 |
| x^2 y^2 | 2.998600E-04 | -2.051100E-05 | -5.683900E-04 |  | 7.955500E-04 | 3.497300E-05 | 3.528300E-05 | 0.0020997 |
| x^0 y^4 | -2.525500E-04 | 1.317300E-04 | 2.399700E-05 |  | -7.588800E-04 | -4.948400E-05 | -5.462400E-05 | -6.919500E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -28.01 | 0 | 0 | decenter first |
| 6 | 0 | -2.1013674 | -45 | 0 | 0 | decenter first |
| 8 | 0 | 1.9314737 | -16.99 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 180 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -180 | 0 | 90 | decenter first |
| 14 | 0 | 0 | 21.1 | 0 | 0 | decenter first |
| 16 | 0 | 1.5707642 | 45.09 | 0 | 0 | decenter first |
| 18 | 0 | -2.1337119 | 24.25 | 0 | 0 | decenter first |
| 20 | 0 | 0.030734 | -0.44 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 4.0 | mm | 0.04 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 4.0 | mm | 0.04 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.003 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
