# Headset eyepiece with 8 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-5
- source: US7019909B2
- example: fifth numerical example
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
eight reflections in all, and passes the same faces several times. A second small block sits next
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
- Stop: surface 1, diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.8845712 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -588.1717 | 17.3138626 | 1.5745 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -105.6048 | -17.5965027 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -588.1717 | 21.4886471 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -192.6476 | -29.1332953 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -588.1717 | 21.4886471 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -192.6476 | -29.1332953 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -588.1717 | 17.3138626 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -105.6048 | 5.5326297 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | 17.3051 | -1.6109799 | 1.5745 / 33.8 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | -617.7426 | -12.1164221 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 70.1181 | 23.0269434 | mirror | mirror inside the prism, surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | -617.7426 | 3.6550165 | air | surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | -42.164 | -1.0496 | -42.164 | -26.909 | -42.164 | -26.909 | -42.164 | -1.0496 | -0.66288 | -1681.2 | 1.6255 | -1681.2 |
| x^0 y^1 | 2.129800E-07 | 1.377400E-05 | 2.129800E-07 | -8.382400E-06 | 2.129800E-07 | -8.382400E-06 | 2.129800E-07 | 1.377400E-05 | 2.070400E-05 | -1.359000E-06 | 7.214400E-06 | -1.359000E-06 |
| x^2 y^0 | 0.00125862 | -2.413545E-04 | 0.00125862 | -2.250842E-04 | 0.00125862 | -2.250842E-04 | 0.00125862 | -2.413545E-04 | -0.0115202 | -2.513851E-04 | 1.664370E-04 | -2.513851E-04 |
| x^0 y^2 | 4.577587E-04 | -6.469877E-04 | 4.577587E-04 | 9.191278E-04 | 4.577587E-04 | 9.191278E-04 | 4.577587E-04 | -6.469877E-04 | -0.00587782 | 4.501477E-04 | -0.00213778 | 4.501477E-04 |
| x^2 y^1 | -4.395147E-05 | -6.930000E-05 | -4.395147E-05 | -4.844340E-05 | -4.395147E-05 | -4.844340E-05 | -4.395147E-05 | -6.930000E-05 | -9.549600E-05 | -7.563000E-06 | 1.871850E-05 | -7.563000E-06 |
| x^0 y^3 | 1.422453E-05 | -4.448000E-06 | 1.422453E-05 | 3.291260E-05 | 1.422453E-05 | 3.291260E-05 | 1.422453E-05 | -4.448000E-06 | -9.576000E-06 | 5.239000E-06 | -2.066830E-05 | 5.239000E-06 |
| x^4 y^0 | -4.413370E-07 | 3.196482E-07 | -4.413370E-07 | -6.089676E-07 | -4.413370E-07 | -6.089676E-07 | -4.413370E-07 | 3.196482E-07 | -1.632443E-05 | -7.815600E-08 | -6.451548E-07 | -7.815600E-08 |
| x^2 y^2 | -1.247538E-06 | 1.983300E-07 | -1.247538E-06 | -2.632320E-06 | -1.247538E-06 | -2.632320E-06 | -1.247538E-06 | 1.983300E-07 | -3.515334E-05 | 1.629408E-06 | 3.751080E-07 | 1.629408E-06 |
| x^0 y^4 | -1.769770E-07 | 3.905138E-07 | -1.769770E-07 | -5.983924E-07 | -1.769770E-07 | -5.983924E-07 | -1.769770E-07 | 3.905138E-07 | -1.465219E-05 | 1.715640E-07 | -6.195772E-07 | 1.715640E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.4419881 | -1.589 | 0 | 0 | decenter first |
| 4 | 0 | -4.1987911 | 22.629 | 0 | 0 | decenter first |
| 6 | 0 | -2.7861763 | -22.629 | 0 | 0 | decenter first |
| 8 | 0 | 23.805219 | -23.219 | 0 | 0 | decenter first |
| 10 | 0 | -13.4052792 | 23.219 | 0 | 0 | decenter first |
| 12 | 0 | 23.805219 | -23.219 | 0 | 0 | decenter first |
| 14 | 0 | -13.4052792 | 23.219 | 0 | 0 | decenter first |
| 16 | 0 | -4.1987911 | 22.629 | 0 | 0 | decenter first |
| 18 | 0 | -18.9918643 | 48.467 | 0 | 0 | decenter first |
| 20 | 0 | 14.7562723 | -50.134 | 0 | 0 | decenter first |
| 22 | 0 | -25.3833791 | -29.436 | 0 | 0 | decenter first |
| 24 | 0 | 16.1518883 | 29.436 | 0 | 0 | decenter first |
| 26 | 0 | -14.0903981 | -36.754 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.25 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.19 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 9.1 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = -10.52 in the axes of this plane. The middle of
  the picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.017 to 0.033 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
