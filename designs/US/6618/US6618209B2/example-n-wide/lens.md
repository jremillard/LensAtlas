# Folded camera lens with three bendable mirrors, wide angle

- lens: US6618209B2/example-n-wide
- source: US6618209B2
- example: Example N, wide angle, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 30.4
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". A thin plate with free curved
faces and three bendable mirrors. All three change their shape for zooming, nothing else moves.
This is the state "wide angle" of Example N. The other states have folders of their own, because
the shape of the mirrors is different.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.5), (0, -19.5), (25, 0), (25, 19.5), (25,
  -19.5).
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
| x^2 y^0 | -0.027232 | 0.0094468 | 0.0019919 | 0.021674 | 0.024519 |
| x^0 y^2 | -0.00901 | -0.0028157 | 0.012928 | 0.020348 | 0.020736 |
| x^2 y^1 |  |  | 0.0015372 | 0.0011708 | 0.0011245 |
| x^0 y^3 |  |  | 0.0010348 | 0.0010584 | 5.688300E-04 |
| x^4 y^0 | -7.505400E-04 | -8.974100E-04 | 1.048400E-04 | -9.703300E-05 | 1.950100E-04 |
| x^2 y^2 | 0.0021618 | 0.0019448 | 1.486600E-04 | 1.707300E-05 | -6.519900E-05 |
| x^0 y^4 | 1.454900E-05 | -3.378000E-04 | 1.917600E-04 | -8.875700E-05 | 6.942800E-05 |
| x^4 y^1 |  |  | -1.754300E-04 | -8.459700E-05 | -1.056200E-04 |
| x^2 y^3 |  |  | -3.287700E-05 | -1.049700E-04 | -1.193800E-04 |
| x^0 y^5 |  |  | 2.096200E-05 | 1.051700E-05 | 8.114100E-06 |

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
| height_x | image height in x | (25, 0) | 1.8 | mm | 0.14 | printed | text, size of the image |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.014 to
  0.030 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
