# Eyepiece for a head-worn display with a freeform prism, 37.8 mm, 30 x 22.72 degrees

- lens: US6097542A/example-1
- source: US6097542A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 37.83
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism with free curved faces, and a small display. The light is thrown to and fro inside
the prism, so the display can sit close to the head. By Olympus, from the patent "Optical system
having reflecting surface of non-rotationally symmetric surface configuration".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z from surface 1 and tilt. Where it
  gives no Z, the distance behind the surface before counts along the axis of the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.36), (0, -11.36), (15, 0), (15, 11.36),
  (15, -11.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 72.528 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 10.0478665 | 1.5163 / 64.15 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.5857442 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -31.2975397 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.020837 | 0.0031195 | 0.020837 |
| x^0 y^2 | -0.0014036 | -0.004417 | -0.0014036 |
| x^2 y^1 | -3.521300E-04 | 3.986400E-05 | -3.521300E-04 |
| x^0 y^3 | 2.734600E-04 | -6.152100E-05 | 2.734600E-04 |
| x^4 y^0 | -7.505100E-06 | -1.894400E-06 | -7.505100E-06 |
| x^2 y^2 | -2.759700E-05 | -7.081200E-06 | -2.759700E-05 |
| x^0 y^4 | 1.863500E-05 | 1.131700E-06 | 1.863500E-05 |
| x^4 y^1 | 2.487800E-07 | -5.558000E-08 | 2.487800E-07 |
| x^2 y^3 | -9.145600E-08 | -1.012100E-07 | -9.145600E-08 |
| x^0 y^5 | 1.275100E-07 | 1.025400E-07 | 1.275100E-07 |
| x^6 y^0 | -6.589000E-09 | -2.524300E-09 | -6.589000E-09 |
| x^4 y^2 | 2.172100E-08 | 5.936800E-09 | 2.172100E-08 |
| x^2 y^4 | 8.793700E-09 | 2.940000E-10 | 8.793700E-09 |
| x^0 y^6 | -5.552400E-09 | -8.448000E-10 | -5.552400E-09 |
| x^2 y^5 | 2.510900E-10 | 1.474200E-10 | 2.510900E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 10.574 | 19.71 | 0 | 0 | decenter first |
| 4 | 0 | -8.6585506 | -2.97 | 0 | 0 | decenter first |
| 6 | 0 | 9.1675313 | 2.97 | 0 | 0 | decenter first |
| 8 | 0 | -3.282724 | 8.36 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system, H = 1 mm | 37.83 | mm | 1.8 | printed | text, table of the values of the conditions |
| f_y | focal length in y | the same in y | 36.33 | mm | 1.6 | printed | text, table of the values of the conditions |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.021 to
  0.123 mm (rms diameter).
- Focal length: the patent prints Fx7 = 37.83 mm and Fy6 = 36.33 mm, from a ray 1 mm beside the
  axial ray. Traced this way they are 39.00 mm and 37.42 mm. It is not known where the small
  difference comes from; the picture is sharp.
- A face that is used more than once has a row for each pass.
- Misprints: with the table as printed the edge of the picture is not sharp. It is with two
  changed signs: C_16 of the second face as -1.8944 x 10^-6 (printed without the minus sign) and
  C_32 of the first face as 2.5109 x 10^-10 (printed with one). They were found by a search over
  all signs and digits, so they are likely but not certain.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
