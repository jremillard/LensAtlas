# Folded camera lens with freeform prism, 6.83 mm, F/2.8

- lens: US6249391B1/example-4
- source: US6249391B1
- example: Example 4, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.83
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

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.439.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.35), (0, -20.35), (26.31, 0), (26.31,
  20.35), (26.31, -20.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | sphere | -108.73 | 1.57 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -612.15 | -6.8197866 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -4.4354813 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | 35.55 | 6.1364084 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.5015876 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 2.430800E-04 | -2.646400E-05 |
| 8 | 0 | 3.359300E-05 | -5.566100E-07 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.016502 |
| x^0 y^2 | -0.011486 |
| x^2 y^1 | -3.971500E-04 |
| x^0 y^3 | -3.860400E-04 |
| x^4 y^0 | -4.590400E-07 |
| x^2 y^2 | -8.432400E-06 |
| x^0 y^4 | -6.996500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -49.99 | 0 | 0 | decenter first |
| 5 | 0 | -8.1137544 | 104.53 | 0 | 0 | decenter first |
| 7 | 0 | -2.1077726 | -51.66 | 0 | 0 | decenter first |
| 9 | 0 | 3.0121241 | -26.02 | 0 | 0 | decenter first |
| 11 | 0 | 0.0031391 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 6.83 | mm | 0.068 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 6.7 | mm | 0.067 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.31, 0) | 2.69 | mm | 0.41 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.35) | 2.015 | mm | 0.35 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.030 to
  0.384 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/2.8. The diameter is the focal length in x divided by
  it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
