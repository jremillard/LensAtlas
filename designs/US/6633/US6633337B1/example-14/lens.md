# Folded camera lens with a freeform prism, 5.51 mm

- lens: US6633337B1/example-14
- source: US6633337B1
- example: Example 14, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 5.51
- half_field_deg: 26.0
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which one prism with free curved faces folds the light. It is made for a small
electronic camera.  By Olympus, from the patent "Electronic camera".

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

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.31), (0, -16.31), (21.32, 0), (21.32,
  16.31), (21.32, -16.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.487 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.5252178 | 1.8061 / 50.9 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.0559588 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.3442211 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.6625376 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 6 in the patent |
| 12 | sphere | infinity | 0.4 | 1.5163 / 64.1 | surface 7 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.061395 | 0.018072 | -0.041643 | 0.018072 |
| x^0 y^2 | 0.0069172 | 0.029915 | -0.053125 | 0.029915 |
| x^2 y^1 | 0.0093979 | -1.385500E-04 | 3.201700E-05 | -1.385500E-04 |
| x^0 y^3 | -0.0086695 | -0.0014235 | 6.498700E-04 | -0.0014235 |
| x^4 y^0 | -0.0010032 | 2.992600E-05 | -1.489900E-04 | 2.992600E-05 |
| x^2 y^2 | -0.0066955 | -5.144900E-04 | -2.541800E-04 | -5.144900E-04 |
| x^0 y^4 | -1.116800E-04 | 1.762700E-04 | -2.135800E-04 | 1.762700E-04 |
| x^4 y^1 |  | 2.842500E-05 | 1.643100E-05 | 2.842500E-05 |
| x^2 y^3 |  | 2.259800E-04 | 3.555600E-05 | 2.259800E-04 |
| x^0 y^5 |  | -2.075200E-05 | 2.096000E-06 | -2.075200E-05 |
| x^4 y^2 |  | 4.291500E-06 |  | 4.291500E-06 |
| x^2 y^4 |  | -3.980700E-05 |  | -3.980700E-05 |
| x^0 y^6 |  | -8.578700E-06 |  | -8.578700E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -14.82 | 0 | 0 | decenter first |
| 4 | 0 | 0.1327236 | 57.91 | 0 | 0 | decenter first |
| 6 | 0 | 2.5135863 | -143.49 | 0 | 0 | decenter first |
| 8 | 0 | 1.3920461 | 143.49 | 0 | 0 | decenter first |
| 10 | 0 | -0.7088475 | 13.45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.026 mm (rms diameter).
- Focal length: the patent prints none for this example. 5.51 mm was traced with a ray close to
  the axial ray (in y it is 5.36 mm).
- A face that is used more than once has a row for each pass.
- The patent prints C_7 of free-form surface 1 as 6.1395 x 10^-2. With it the light spots are 0.9
  mm wide. With the minus sign, -6.1395 x 10^-2, they are 0.01 to 0.03 mm, so this is used.
- The patent prints focal lengths of 8.292 mm in x and 8.076 mm in y. They are the values inside
  the cover glass, which touches the sensor: divided by its index of 1.5163 they are 5.47 and 5.33
  mm.
- The patent prints the distance of the object as -1000. A camera takes pictures of real things,
  so 1000 mm in front of the stop is used. The picture is sharp in both cases.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
