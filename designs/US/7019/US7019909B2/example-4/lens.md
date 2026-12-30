# Headset eyepiece with 7 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-4
- source: US7019909B2
- example: fourth numerical example
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 24.9
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a headset. It shows a small display of 10 x 7.5 mm as a large picture far away, 50
degrees over the diagonal. The light is thrown to and fro inside a thin prism with curved faces,
seven reflections in all, and passes the same faces several times. A second small block sits next
to the display. The list starts at the eye and runs to the display. By Canon, from the patent
"Optical system, image display apparatus, and image taking apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  the pupil of the eye, with Z along the line of sight. It counts tilts counterclockwise, with z
  to the right and y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the shapes with the coefficients c4 to c14 of fixed
  combinations of x and y, and calls K c1 or k. They were multiplied out into plain powers here.
  Their constant part moves the whole surface along its z axis, it is in the thicknesses.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 7.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.9250911 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 10652.1018 | 7.8329398 | 1.5745 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -103.0245 | -7.8624481 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 10652.1018 | 20.191937 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -298.6735 | -28.1067492 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 10652.1018 | 20.191937 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -298.6735 | -28.1067492 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | 10652.1018 | 7.8329398 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -103.0245 | 21.5343189 | 1.5745 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | -46.1075 | -20.0726016 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | 41.4645 | -7.3105643 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 179.86 | -1.9715 | 179.86 | 3.5406 | 179.86 | 3.5406 | 179.86 | -1.9715 | 0.66209 | 1.2508 |
| x^0 y^1 | 8.936800E-06 | 2.891000E-05 | 8.936800E-06 | 9.997800E-06 | 8.936800E-06 | 9.997800E-06 | 8.936800E-06 | 2.891000E-05 | -3.122000E-05 | -3.188400E-04 |
| x^2 y^0 | -8.574145E-04 | 0.00189336 | -8.574145E-04 | -0.00147445 | -8.574145E-04 | -0.00147445 | -8.574145E-04 | 0.00189336 | -9.437913E-04 | 0.0318899 |
| x^0 y^2 | 4.930360E-04 | 0.00132826 | 4.930360E-04 | 4.833354E-05 | 4.930360E-04 | 4.833354E-05 | 4.930360E-04 | 0.00132826 | -1.897187E-05 | -0.0120979 |
| x^2 y^1 | -1.346328E-05 | -3.894630E-05 | -1.346328E-05 | 7.623900E-06 | -1.346328E-05 | 7.623900E-06 | -1.346328E-05 | -3.894630E-05 | 1.680330E-04 | 0.00291585 |
| x^0 y^3 | -1.338584E-05 | -4.483790E-05 | -1.338584E-05 | -2.253690E-05 | -1.338584E-05 | -2.253690E-05 | -1.338584E-05 | -4.483790E-05 | 6.429000E-06 | -3.342700E-04 |
| x^4 y^0 | -3.812260E-07 | 1.044005E-06 | -3.812260E-07 | -5.796480E-07 | -3.812260E-07 | -5.796480E-07 | -3.812260E-07 | 1.044005E-06 | 1.128930E-06 | 4.115200E-05 |
| x^2 y^2 | 3.555720E-07 | 2.481762E-06 | 3.555720E-07 | -1.575360E-07 | 3.555720E-07 | -1.575360E-07 | 3.555720E-07 | 2.481762E-06 | 2.037060E-06 | -1.854480E-05 |
| x^0 y^4 | -7.520200E-08 | 1.140901E-06 | -7.520200E-08 | -1.784640E-07 | -7.520200E-08 | -1.784640E-07 | -7.520200E-08 | 1.140901E-06 | -1.110350E-06 | 8.783200E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.4280039 | 2.478 | 0 | 0 | decenter first |
| 4 | 0 | -2.1599195 | 30.029 | 0 | 0 | decenter first |
| 6 | 0 | -2.0499045 | -30.029 | 0 | 0 | decenter first |
| 8 | 0 | 22.6243176 | -26.203 | 0 | 0 | decenter first |
| 10 | 0 | -11.3835283 | 26.203 | 0 | 0 | decenter first |
| 12 | 0 | 22.6243176 | -26.203 | 0 | 0 | decenter first |
| 14 | 0 | -11.3835283 | 26.203 | 0 | 0 | decenter first |
| 16 | 0 | -2.1599195 | 30.029 | 0 | 0 | decenter first |
| 18 | 0 | -7.9150759 | 7.477 | 0 | 0 | decenter first |
| 20 | 0 | -28.6688997 | -0.135 | 0 | 0 | decenter first |
| 22 | 0 | 0.0006008 | 9.595 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.27 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.71 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 11.0 | deg | 0.1 | printed | below the table |
| beta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 47.1937 | deg | 0.1 | printed | below the table |
| alpha | angle between the middle ray before and after the mirror, at surface 7 of the patent | field (0, 0) | 67.3932 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = 18.32 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.040 to 0.079 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
