# Folded camera lens with a bendable mirror, 8.94 mm, F/4.05, telephoto, near focus

- lens: US6618209B2/example-x-tele-near
- source: US6618209B2
- example: Example X, telephoto, near focus, in text.md
- type: camera lens, folded
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- f_number: 4.05
- half_field_deg: 17.5
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". A zoom lens with a bendable
mirror that folds the light by 90 degrees. The mirror is flat for far objects and bends for near
ones, so no lens moves for focusing. This is the state "telephoto, near focus" of Example X. The
other states have folders of their own, because the shape of the mirrors is different.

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
- Stop: surface 6.
- Entrance pupil diameter 2.207.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.72), (0, -10.72), (14.16, 0), (14.16,
  10.72), (14.16, -10.72).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 476.829 | 0.8277 | 1.72916 / 54.68 | surface 1 in the patent |
| 2 | sphere | 10.7073 | 6.0011 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -2.6868502 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -0.336 | air | stop, surface 4 in the patent |
| 7 | sphere | 40.5577 | -9.3684 | 1.84666 / 23.78 | surface 5 in the patent |
| 8 | even asphere | 11.246 | -0.1208 | air | surface 6 in the patent |
| 9 | sphere | -5.656 | -4.1371 | 1.744 / 44.78 | surface 7 in the patent |
| 10 | sphere | 4.8138 | -0.7991 | 1.84666 / 23.78 | surface 8 in the patent |
| 11 | sphere | -4.5743 | -0.8756 | air | surface 9 in the patent |
| 12 | sphere | -25.1834 | -0.799 | 1.48749 / 70.23 | surface 10 in the patent |
| 13 | sphere | -7.2677 | -8.7426 | air | surface 11 in the patent |
| 14 | sphere | -9.5169 | -3.9925 | 1.48749 / 70.23 | surface 12 in the patent |
| 15 | even asphere | 6.7051 | -0.1082 | air | surface 13 in the patent |
| 16 | sphere | infinity | -1 | 1.51633 / 64.14 | surface 14 in the patent |
| 17 | sphere | infinity | -1 | 1.54771 / 62.84 | surface 15 in the patent |
| 18 | sphere | infinity | -0.8 | air | surface 16 in the patent |
| 19 | sphere | infinity | -0.7 | 1.51633 / 64.14 | surface 17 in the patent |
| 20 | sphere | infinity | -1.1481 | air | surface 18 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.639900E-05 | 1.288900E-06 | 2.997600E-07 | 0 |
| 15 | 0 | -0.0021356 | 8.154800E-05 | -5.264900E-06 | 1.437500E-07 |

| term | surface 4 |
|---|---|
| K | 0 |
| x^2 y^0 | -7.967900E-04 |
| x^0 y^2 | -3.981900E-04 |
| x^2 y^1 | -1.484400E-05 |
| x^0 y^3 | 4.552800E-06 |
| x^4 y^0 | -2.548300E-06 |
| x^2 y^2 | -5.221200E-06 |
| x^0 y^4 | -1.067600E-06 |
| x^4 y^1 | 2.791500E-06 |
| x^2 y^3 | -2.969200E-06 |
| x^0 y^5 | 6.496700E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 5 | 0 | 2.6868502 | 45 | 0 | 0 | decenter first |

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
- The table of the variable spaces has the wide angle and the telephoto end exchanged: with the
  printed names the focal lengths are 8.9 mm at the wide angle end and 4.58 mm at the telephoto
  end. The names here follow the focal lengths of the text.
- The tilt of the mirror stands two lines too low in the table, at surface 5.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.029 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
