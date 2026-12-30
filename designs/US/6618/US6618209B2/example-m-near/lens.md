# Folded camera lens with a bendable mirror, 6.4 mm, F/3.5, near focus

- lens: US6618209B2/example-m-near
- source: US6618209B2
- example: Example M, near focus, in text.md
- type: camera lens, folded
- elements: 7
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- f_number: 3.5
- half_field_deg: 26.3
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". Behind an ordinary camera
lens a bendable mirror folds the light by 90 degrees. It is flat for far objects and bends for
near ones. This is the state "near focus" of Example M. The other states have folders of their
own, because the shape of the mirrors is different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the light and the tilt of each mirror. The axis is turned by
  twice the tilt at a mirror. The tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter 1.829.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.52), (0, -16.52), (21.58, 0), (21.58,
  16.52), (21.58, -16.52).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 14.04 | 1.85 | 1.8467 / 23.8 | surface 1 in the patent |
| 2 | sphere | 24.9 | 2.21 | air | surface 2 in the patent |
| 3 | sphere | 21.02 | 1.94 | 1.7891 / 25.4 | surface 3 in the patent |
| 4 | sphere | -16.31 | 1 | 1.7725 / 49.6 | surface 4 in the patent |
| 5 | sphere | 3.88 | 6.18 | air | surface 5 in the patent |
| 6 | sphere | infinity | 1.33 | air | stop, surface 6 in the patent |
| 7 | sphere | -7.3 | 1.11 | 1.8204 / 28.8 | surface 7 in the patent |
| 8 | sphere | 9.09 | 2.12 | 1.6698 / 56.6 | surface 8 in the patent |
| 9 | sphere | -7 | 0.5 | air | surface 9 in the patent |
| 10 | sphere | 29.43 | 3 | 1.6835 / 56 | surface 10 in the patent |
| 11 | sphere | -10.92 | 5.5 | air | surface 11 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -3.8890873 | mirror | surface 12 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -7.85 | -3 | 1.5568 / 63.2 | surface 13 in the patent |
| 16 | sphere | -37.04 | -5.43 | air | surface 14 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 13 |
|---|---|
| K | 0 |
| x^2 y^0 | -0.0010215 |
| x^0 y^2 | -5.369300E-04 |
| x^2 y^1 | 7.281000E-06 |
| x^0 y^3 | 9.576000E-06 |
| x^4 y^0 | 3.228300E-06 |
| x^2 y^2 | 4.241900E-06 |
| x^0 y^4 | 5.740000E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 14 | 0 | -3.8890873 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The radii behind the mirror count for an axis that does not turn round at the mirror, although
  the distances are printed without a minus sign. With the usual reading the image is far out of
  focus and too large. This way the rays meet within 0.02 mm.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.015 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
