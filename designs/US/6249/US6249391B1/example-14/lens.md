# Folded camera lens with freeform prism, 6.44 mm, F/2.8

- lens: US6249391B1/example-14
- source: US6249391B1
- example: Example 14, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.44
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. One prism does all the work, behind the
stop. By Olympus, from the patent "Image-forming optical system".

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
- Stop: surface 1.
- Entrance pupil diameter 2.3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.35), (0, -20.35), (26.31, 0), (26.31,
  20.35), (26.31, -20.35), (-26.31, 0), (-26.31, 20.35), (-26.31, -20.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 2 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.6873629 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 7.6702136 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -10.3089938 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -0.1999982 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.030124 | -2.249900E-04 | 0.014136 | -0.013495 |
| x^0 y^2 | 0.002983 | 0.0066561 | 0.0065846 | -0.0165 |
| x^3 y^0 | 0.0015193 | 6.326700E-04 | 1.947200E-06 | 2.248400E-05 |
| x^2 y^1 | -0.0013685 | -9.433000E-05 | -1.328000E-04 | 1.319600E-04 |
| x^1 y^2 | 0.0029923 | 5.510100E-04 | -6.113700E-05 | -5.804200E-05 |
| x^0 y^3 | 0.007095 | 7.159700E-04 | -4.069100E-04 | -8.043200E-05 |
| x^4 y^0 | 0.002218 | 4.903800E-04 | -1.108900E-05 | -2.309600E-05 |
| x^3 y^1 | -0.0010459 | -1.819200E-04 | 6.076400E-06 | 4.687600E-06 |
| x^2 y^2 | 7.271900E-04 | 3.927700E-04 | 7.825700E-05 | 6.617600E-05 |
| x^1 y^3 | 0.0014258 | 1.435900E-04 | 7.201200E-06 | 6.157300E-06 |
| x^0 y^4 | 0.0041441 | 1.182500E-04 | 2.899300E-07 | -1.136600E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -9.6873629 | -45 | -21.82 | 90 | decenter first |
| 7 | 0 | 3.0689123 | -45.3 | 0 | 0 | decenter first |
| 9 | 0 | -4.4806972 | -22.88 | -0.24 | -180 | decenter first |
| 11 | 0.0008378 | 0 | 0 | 0 | 90 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 6.44 | mm | 0.064 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 6.66 | mm | 0.067 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.31, 0) | 2.69 | mm | 0.26 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.35) | 2.015 | mm | 0.35 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.035 to
  0.113 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/2.8. The diameter is the focal length in x divided by
  it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
