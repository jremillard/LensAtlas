# Folded camera lens with three bendable mirrors, middle position

- lens: US6618209B2/example-n-standard
- source: US6618209B2
- example: Example N, middle position, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 21.6
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". A thin plate with free curved
faces and three bendable mirrors. All three change their shape for zooming, nothing else moves.
This is the state "middle position" of Example N. The other states have folders of their own,
because the shape of the mirrors is different.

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
- Stop: surface 7.
- Entrance pupil diameter 1.41.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.5), (0, -13.5), (17.5, 0), (17.5, 13.5),
  (17.5, -13.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 1.53 | 1.5163 / 64.1 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.8693318 | air | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -3.8181591 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 6.84 | air | stop, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.8579119 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 5.8291344 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.027232 | 0.0094468 | -0.0056151 | 0.021396 | 0.018684 |
| x^0 y^2 | -0.00901 | -0.0028157 | 0.0038192 | 0.014238 | 0.02316 |
| x^2 y^1 |  |  | -1.377200E-04 | -1.638500E-04 | -9.675700E-04 |
| x^0 y^3 |  |  | 3.059500E-04 | 7.938500E-04 | 7.392200E-05 |
| x^4 y^0 | -7.505400E-04 | -8.974100E-04 | -3.030200E-05 | 3.976400E-05 | 9.366300E-06 |
| x^2 y^2 | 0.0021618 | 0.0019448 | 3.063900E-04 | -1.983100E-05 | 6.928000E-05 |
| x^0 y^4 | 1.454900E-05 | -3.378000E-04 | 1.191500E-04 | -6.528400E-05 | 8.688400E-05 |
| x^4 y^1 |  |  | 2.658900E-05 | 3.149200E-05 | 3.022900E-05 |
| x^2 y^3 |  |  | 2.523900E-05 | -1.996900E-05 | -2.326600E-05 |
| x^0 y^5 |  |  | 1.417200E-05 | 8.387000E-06 | 4.745600E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0.9 | 0 | 0 | decenter first |
| 4 | 0 | 0.0650775 | 38.93 | 0 | 0 | decenter first |
| 6 | 0 | 3.2351447 | -129.83 | 0 | 0 | decenter first |
| 8 | 0 | 1.19 | -165.83 | 0 | 0 | decenter first |
| 10 | 0 | -1.7178521 | -130.07 | 0 | 0 | decenter first |
| 12 | 0 | -2.8304756 | 25.9 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (17.5, 0) | 1.8 | mm | 0.14 | printed | text, size of the image |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.020 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
