# Eyepiece for a head-worn display with a freeform prism, 20.9 mm, 38 x 28.96 degrees

- lens: US6028709A/example-2
- source: US6028709A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 20.9
- half_field_deg: 23.3
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism with free curved faces, and a small display. The light is thrown to and fro inside
the prism, so the display can sit close to the head. The faces are shaped so that straight lines
stay straight in the picture. By Olympus, from the patent "Image display apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.48), (0, -14.48), (19, 0), (19, 14.48),
  (19, -14.48).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.97 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 8.8234107 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.738454 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.9297695 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.8925142 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0048152 | -0.0098846 | -0.0048152 | -0.024529 |
| x^0 y^2 | -0.0017302 | -0.0076128 | -0.0017302 | -0.023435 |
| x^2 y^1 | -1.004700E-04 | 4.415400E-06 | -1.004700E-04 | 5.247500E-04 |
| x^0 y^3 | -1.215700E-04 | -3.564400E-05 | -1.215700E-04 | -0.0011009 |
| x^4 y^0 | -1.883600E-06 | -1.253800E-06 | -1.883600E-06 | 1.148000E-04 |
| x^2 y^2 | -5.407800E-07 | 1.199100E-07 | -5.407800E-07 | 1.515200E-04 |
| x^0 y^4 | -3.476200E-06 | 4.818300E-07 | -3.476200E-06 | 5.855500E-05 |
| x^4 y^1 | -2.087300E-07 | -7.236200E-08 | -2.087300E-07 | -1.673300E-06 |
| x^2 y^3 | 2.578400E-08 | -3.931600E-08 | 2.578400E-08 | -3.378700E-06 |
| x^0 y^5 | -4.644700E-08 | -2.489200E-08 | -4.644700E-08 | 3.818800E-06 |
| x^6 y^0 | -8.164700E-10 | -2.753000E-10 | -8.164700E-10 | -3.216200E-07 |
| x^4 y^2 | -2.210200E-09 | 3.305000E-11 | -2.210200E-09 | -2.109400E-07 |
| x^2 y^4 | -6.700900E-10 | -5.699800E-09 | -6.700900E-10 | 7.283100E-08 |
| x^0 y^6 | 3.833200E-10 | 1.746900E-09 | 3.833200E-10 | -3.230700E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.991 | -6.35 | 0 | 0 | decenter first |
| 4 | 0 | -10.7206571 | 27.1 | 0 | 0 | decenter first |
| 6 | 0 | 5.5242064 | -27.1 | 0 | 0 | decenter first |
| 8 | 0 | 9.1058202 | -52.17 | 0 | 0 | decenter first |
| 10 | 0 | -0.2501406 | 15.84 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.049 to
  0.078 mm (rms diameter).
- Focal length: the patent prints none for this example. 20.9 mm was traced with a ray close to
  the axial ray (in y it is 21.07 mm).
- A face that is used more than once has a row for each pass.
- Sharpness: the lens is probably made for a picture 1 m in front of the eye. With it the spots
  measure 0.034 mm on average, with an object at infinity 0.068 mm. The patent does not print an
  object distance.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
