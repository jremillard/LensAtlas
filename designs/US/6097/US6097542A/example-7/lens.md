# Eyepiece for a head-worn display with a freeform prism, 30.7 mm, 35 x 26.6 degrees

- lens: US6097542A/example-7
- source: US6097542A
- example: Example 7, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 30.74
- half_field_deg: 21.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 43.489 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 24.0712305 | 1.5163 / 64.15 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -19.1545181 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.2209422 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.0086572 | -0.0030708 | 0.0086572 |
| x^0 y^2 | 0.010401 | -0.0025798 | 0.010401 |
| x^2 y^1 | 2.045600E-04 | -3.390900E-06 | 2.045600E-04 |
| x^0 y^3 | 9.826700E-05 | -3.202400E-05 | 9.826700E-05 |
| x^4 y^0 | 4.050600E-06 | 3.498100E-06 | 4.050600E-06 |
| x^2 y^2 | 1.626200E-06 | 4.342700E-06 | 1.626200E-06 |
| x^0 y^4 | -9.422600E-06 | 2.943000E-06 | -9.422600E-06 |
| x^4 y^1 | 1.535500E-07 | 5.466600E-08 | 1.535500E-07 |
| x^2 y^3 | 2.107200E-07 | 4.089500E-08 | 2.107200E-07 |
| x^0 y^5 | 3.266900E-07 | -2.876300E-08 | 3.266900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -10.123 | -20.33 | 0 | 0 | decenter first |
| 4 | 0 | 3.0532051 | 30.64 | 0 | 0 | decenter first |
| 6 | 0 | -14.8946512 | -30.64 | 0 | 0 | decenter first |
| 8 | 0 | 30.3960725 | 34.32 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system, H = 1 mm | 30.74 | mm | 1.2 | printed | text, table of the values of the conditions |
| f_y | focal length in y | the same in y | 30.82 | mm | 0.77 | printed | text, table of the values of the conditions |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.020 to
  0.045 mm (rms diameter).
- Focal length: the patent prints Fx7 = 30.74 mm and Fy6 = 30.82 mm, from a ray 1 mm beside the
  axial ray. Traced this way they are 31.51 mm and 30.30 mm. It is not known where the small
  difference comes from; the picture is sharp.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
