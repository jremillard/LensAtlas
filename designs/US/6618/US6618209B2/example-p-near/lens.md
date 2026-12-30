# Folded camera lens with a bendable mirror, 4.49 mm, F/2.85, near focus

- lens: US6618209B2/example-p-near
- source: US6618209B2
- example: Example P, near focus, in text.md
- type: camera lens, folded
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- f_number: 2.85
- half_field_deg: 31.9
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". A bendable mirror between the
front lenses and the stop folds the light by 90 degrees. It is flat for far objects and bends for
near ones. This is the state "near focus" of Example P. The other states have folders of their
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 200 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter 1.575.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.51), (0, -20.51), (26.51, 0), (26.51,
  20.51), (26.51, -20.51).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 15.6075 | 0.8002 | 1.48749 / 70.23 | surface 1 in the patent |
| 2 | sphere | 5.1199 | 1.4597 | air | surface 2 in the patent |
| 3 | sphere | 30.3986 | 0.8004 | 1.48749 / 70.23 | surface 3 in the patent |
| 4 | sphere | 7.5347 | 4.1718 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -4.9229481 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -0.336 | air | stop, surface 6 in the patent |
| 9 | sphere | -626.6718 | -2.1758 | 1.6968 / 55.53 | surface 7 in the patent |
| 10 | even asphere | 8.6614 | -3.6686 | air | surface 8 in the patent |
| 11 | sphere | -5.0635 | -3.3883 | 1.61272 / 58.72 | surface 9 in the patent |
| 12 | sphere | 18.3551 | -0.8253 | 1.80518 / 25.42 | surface 10 in the patent |
| 13 | sphere | -4.099 | -0.8955 | air | surface 11 in the patent |
| 14 | sphere | -15.5062 | -2.5511 | 1.58913 / 61.14 | surface 12 in the patent |
| 15 | even asphere | 6.9955 | -0.5731 | air | surface 13 in the patent |
| 16 | sphere | infinity | -1 | 1.51633 / 64.14 | surface 14 in the patent |
| 17 | sphere | infinity | -1.29 | 1.54771 / 62.84 | surface 15 in the patent |
| 18 | sphere | infinity | -0.8 | air | surface 16 in the patent |
| 19 | sphere | infinity | -0.75 | 1.51633 / 64.14 | surface 17 in the patent |
| 20 | sphere | infinity | -1.151 | air | surface 18 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.347800E-04 | 1.010800E-06 | -2.461400E-07 | 0 |
| 15 | 0 | -0.0011406 | 1.516400E-05 | -4.012500E-06 | 3.189700E-07 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^2 y^0 | -6.265200E-04 |
| x^0 y^2 | -3.163200E-04 |
| x^2 y^1 | -8.970600E-06 |
| x^0 y^3 | -3.843300E-06 |
| x^4 y^0 | 1.112500E-05 |
| x^2 y^2 | 4.813500E-06 |
| x^0 y^4 | 1.972200E-06 |
| x^4 y^1 | 3.091500E-06 |
| x^2 y^3 | 1.335200E-06 |
| x^0 y^5 | 9.303900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 7 | 0 | 4.9229481 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The mirror is flat for objects far away and bends for near ones. The signs of its coefficients
  count for an axis that points against the incoming light, and so they have the other sign here.
  This was found by tracing: only this way the near object is in focus.
- The patent prints 0.1510 for the last distance. With it the image is 1.000 mm out of focus for
  all fields. With 1.1510 the rays meet within 0.001 mm on the axis, so this is used. The patent
  prints a focal length of 4.90 mm for this Example P and 4.49 mm for Example Q. The tables give
  4.49 mm for P and 4.90 mm for Q, so the two are probably exchanged.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.019 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
