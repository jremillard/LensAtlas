# Folded camera lens with freeform prisms, 5.3 mm

- lens: US6094315A/example-5
- source: US6094315A
- example: Example 5, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.3
- half_field_deg: 31.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them. By Olympus, from the patent "Image-forming optical system".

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
- Stop: surface 13.
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.2), (0, -20.2), (26.1, 0), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.7770456 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -6.2682488 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.0635503 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -10.49 | 3.2738146 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | 1.4924 / 57.6 | surface 6 in the patent |
| 12 | sphere | infinity | 0.5 | air | surface 7 in the patent |
| 13 | sphere | infinity | 1.35 | air | stop, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | 57.47 | 2.9748963 | 1.4924 / 57.6 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -2.4013892 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 3.9547241 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 2.1003614 | air | surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0.75 | 1.4875 / 70.2 | surface 13 in the patent |
| 24 | sphere | infinity | 1.21 | air | surface 14 in the patent |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 5.221400E-04 | -6.750200E-06 | 1.077200E-07 | 7.480200E-10 |
| 15 | 0 | -6.137100E-04 | 1.229500E-04 | -7.774200E-06 | 1.939200E-07 |

| term | surface 3 | surface 5 | surface 7 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0075659 | 0.011526 | 0.0075659 | 0.013738 | 0.033952 | 0.013738 |
| x^0 y^2 | 0.0053214 | 0.014919 | 0.0053214 | 0.0065702 | 0.029239 | 0.0065702 |
| x^2 y^1 | 2.715400E-06 | -5.538300E-05 | 2.715400E-06 | -5.729600E-05 | 3.382500E-04 | -5.729600E-05 |
| x^0 y^3 | -1.568800E-04 | -7.235800E-04 | -1.568800E-04 | 2.775500E-04 | 5.545000E-04 | 2.775500E-04 |
| x^4 y^0 | -5.986600E-06 | -7.124900E-06 | -5.986600E-06 | -7.928700E-07 | 2.851900E-05 | -7.928700E-07 |
| x^2 y^2 | -1.788500E-05 | -2.385000E-05 | -1.788500E-05 | 7.774700E-05 | 3.770400E-05 | 7.774700E-05 |
| x^0 y^4 | 9.991500E-06 | 1.233000E-04 | 9.991500E-06 | 1.093000E-04 | 2.412900E-04 | 1.093000E-04 |
| x^4 y^1 | 3.800000E-06 | 5.470500E-06 | 3.800000E-06 | 2.215400E-05 | 5.302300E-06 | 2.215400E-05 |
| x^2 y^3 | -6.728400E-07 | 1.589700E-07 | -6.728400E-07 | -2.326200E-05 | 4.699000E-07 | -2.326200E-05 |
| x^0 y^5 | -7.894400E-07 | -1.046400E-05 | -7.894400E-07 | -7.097300E-06 | 2.037200E-05 | -7.097300E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.19 | -23.45 | 0 | 0 | decenter first |
| 4 | 0 | -5.5406883 | 34.91 | 0 | 0 | decenter first |
| 6 | 0 | 2.3820909 | -34.91 | 0 | 0 | decenter first |
| 8 | 0 | 5.032679 | -55.5 | 0 | 0 | decenter first |
| 10 | 0 | 1.8619984 | 5.14 | 0 | 0 | decenter first |
| 14 | 0 | -1.91 | -8.36 | 0 | 0 | decenter first |
| 16 | 0 | 1.6045224 | 61.48 | 0 | 0 | decenter first |
| 18 | 0 | 3.4644235 | 35.02 | 0 | 0 | decenter first |
| 20 | 0 | -1.4591289 | -35.02 | 0 | 0 | decenter first |
| 22 | 0 | 2.0496297 | 20.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.1, 0) | 2.5 | mm | 0.12 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.2) | 1.8 | mm | 0.14 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.244 mm (rms diameter).
- Focal length: the text says once for each example that the focal length corresponds to 5 mm. For
  this example 5.3 mm was traced with a ray close to the axial ray (in y it is 5.50 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
