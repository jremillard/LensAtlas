# Eyepiece for a head-worn display with a freeform prism, 28.43 mm

- lens: US5959780A/example-3
- source: US5959780A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.43
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One prism with three curved faces folds the light and
works as the magnifier. The table runs backwards, from the eye to the display. By Olympus, from
the patent "Head-mounted display apparatus comprising a rotationally asymmetric surface".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y and Z from the middle of the pupil, and one
  angle. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C5 for y², C7 for x², C8 for y³ and so
  on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.25), (0, -15.25), (20, 0), (20, 15.25),
  (20, -15.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.527 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 12.0115895 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.7240378 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 17.2688662 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 7.0875592 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.005026 | -0.020055 |
| x^0 y^2 | -0.0045817 | 4.249300E-04 |
| x^2 y^1 | 2.244100E-05 | 1.564600E-04 |
| x^0 y^3 | 3.201500E-05 | -0.0011201 |
| x^4 y^0 | 5.043500E-07 | 2.646400E-05 |
| x^2 y^2 | 7.981500E-07 | 4.380600E-05 |
| x^0 y^4 | -1.879200E-07 | -1.060500E-04 |
| x^4 y^1 | -6.671900E-09 | -1.446100E-06 |
| x^2 y^3 | 1.000200E-08 | -8.096600E-07 |
| x^0 y^5 | -6.867400E-08 | 2.133800E-05 |
| x^6 y^0 | -6.828100E-10 | -5.570100E-09 |
| x^4 y^2 | -1.910300E-10 | -1.609000E-08 |
| x^2 y^4 | -2.295500E-09 | -1.202300E-07 |
| x^0 y^6 | 1.306300E-09 | -1.084100E-06 |
| x^6 y^1 | 1.284700E-11 | 6.682600E-10 |
| x^4 y^3 | 2.810100E-11 | 1.061300E-09 |
| x^2 y^5 | -1.057700E-10 | 5.181600E-09 |
| x^0 y^7 | 1.378400E-10 | 1.818000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -20.65 | 0 | 0 | decenter first |
| 4 | 0 | -2.6459867 | 30.02 | 0 | 0 | decenter first |
| 6 | 0 | -3.7183958 | -30.02 | 0 | 0 | decenter first |
| 8 | 0 | 21.2737848 | -53.93 | 0 | 0 | decenter first |
| 10 | 0 | 3.1613293 | 22.73 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- The patent also gives values of its conditions.

## Notes

- The patent prints the coefficient C8 (y³) of three-dimensional surface 1 as -3.2015e-5. With it
  the upper and lower edges of the picture lie 2.8 mm beside their places and the spots there are
  0.6 to 1 mm wide. With +3.2015e-5 the picture is a rectangle of the same size as in Examples 2,
  4 and 5 and sharp everywhere, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.078 to
  0.101 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.43 mm was traced with a ray close to
  the axial ray (in y it is 27.41 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
