# Folded camera lens with freeform prisms, 6.68 mm, F/3

- lens: US6876390B1/example-1
- source: US6876390B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.68
- f_number: 3
- half_field_deg: 28.4
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other. The
stop is in front. By Olympus, from the patent "Image-forming optical system".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.8), (0, -17.8), (23.45, 0), (23.45, 17.8),
  (23.45, -17.8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 2.17 | 1.5254 / 55.8 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -1.5996324 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 2.5751875 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.4806016 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 2.3623208 | 1.5254 / 55.8 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -2.1784166 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 1.6564559 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.1 | air | surface 9 in the patent |
| 17 | sphere | infinity | 0.55 | 1.5163 / 64.1 | surface 10 in the patent |
| 18 | sphere | infinity | 0.7 | air | surface 11 in the patent |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.054038 | 0.0012719 | -0.017204 | 0.0012719 | -0.023174 | -0.045549 | -0.023174 |
| x^0 y^2 | 0.018678 | -0.002018 | -0.011421 | -0.002018 | -0.0045848 | -0.035862 | -0.0045848 |
| x^2 y^1 |  | 6.920000E-04 | 0.0026819 | 6.920000E-04 | -2.292500E-04 | 0.0010022 | -2.292500E-04 |
| x^0 y^3 |  | -3.211500E-04 | -6.970100E-04 | -3.211500E-04 | -5.440600E-04 | -3.129200E-04 | -5.440600E-04 |
| x^4 y^0 |  | -1.777000E-04 | -3.292200E-04 | -1.777000E-04 | 1.732500E-04 | -1.008500E-04 | 1.732500E-04 |
| x^2 y^2 |  | 9.701700E-05 | 1.924300E-04 | 9.701700E-05 | -4.076100E-06 | -1.709800E-04 | -4.076100E-06 |
| x^0 y^4 |  | -1.586700E-05 | -3.721400E-05 | -1.586700E-05 | -3.744600E-05 | -5.584800E-06 | -3.744600E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 56.36 | 0 | 0 | decenter first |
| 5 | 0 | 2.3976814 | 29.6 | 0 | 0 | decenter first |
| 7 | 0 | -1.2946465 | -29.6 | 0 | 0 | decenter first |
| 9 | 0 | 2.2746916 | -1.47 | 0 | 0 | decenter first |
| 11 | 0 | -0.1695303 | 27.21 | 0 | 0 | decenter first |
| 13 | 0 | -0.9294091 | -27.21 | 0 | 0 | decenter first |
| 15 | 0 | 5.1553035 | -54.89 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system, H = 1 mm | 6.68 | mm | 0.067 | printed | text, table of the values of the conditions |
| f_y | focal length in y | the same in y | 6.50 | mm | 0.065 | printed | text, table of the values of the conditions |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (23.45, 0) | 2.7 | mm | 0.14 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 17.8) | 2.0 | mm | 0.16 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.024 mm (rms diameter).
- Focal length: the patent prints Fx = 6.68 mm and Fy = 6.50 mm. Traced with a ray close to the
  axial ray they are 6.69 mm and 6.51 mm.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
