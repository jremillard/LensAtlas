# Headset eyepiece with 6 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7012756B2/example-7
- source: US7012756B2
- example: seventh numerical example
- type: headset eyepiece
- elements: 3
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
six reflections in all, and passes the same faces several times. A second lens and a third sit
next to the display. The list starts at the eye and runs to the display. By Canon, from the patent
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
- Stop: surface 1, diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.0959553 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -1234.436 | 9.6850582 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -68.5865 | -9.3409739 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -1234.436 | 13.2732867 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -160.8344 | -20.7187057 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -1234.436 | 13.2732867 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -160.8344 | -20.7187057 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -1234.436 | 9.6850582 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -68.5865 | 2.7321945 | 1.5709 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | -22.0342 | 0.663038 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | 12.7154 | 11.4386275 | 1.5709 / 33.8 | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | -41.131 | 11.5062136 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 74.625 | -3.142 | 74.625 | -11.2 | 74.625 | -11.2 | 74.625 | -3.142 | -0.10272 | -0.49079 | -4.3066 |
| x^0 y^1 | -1.952060E-06 | -3.218000E-06 | -1.952060E-06 | 1.653400E-05 | -1.952060E-06 | 1.653400E-05 | -1.952060E-06 | -3.218000E-06 | 2.541200E-05 | 1.490780E-05 | 6.180200E-05 |
| x^2 y^0 | -1.526878E-05 | -7.277248E-04 | -1.526878E-05 | -0.0010264 | -1.526878E-05 | -0.0010264 | -1.526878E-05 | -7.277248E-04 | 5.484464E-04 | 2.896757E-04 | -0.00120313 |
| x^0 y^2 | 1.942680E-04 | 4.618593E-04 | 1.942680E-04 | 7.732676E-05 | 1.942680E-04 | 7.732676E-05 | 1.942680E-04 | 4.618593E-04 | 7.833463E-04 | 1.230252E-04 | 1.729509E-04 |
| x^2 y^1 | -2.811510E-06 | -1.635480E-05 | -2.811510E-06 | 1.627800E-05 | -2.811510E-06 | 1.627800E-05 | -2.811510E-06 | -1.635480E-05 | -2.039220E-05 | -6.806970E-05 | -2.849640E-04 |
| x^0 y^3 | 4.841290E-06 | 1.188760E-05 | 4.841290E-06 | -3.849400E-05 | 4.841290E-06 | -3.849400E-05 | 4.841290E-06 | 1.188760E-05 | -4.402660E-05 | -7.125700E-06 | -2.861600E-05 |
| x^4 y^0 | -3.953480E-08 | 1.178925E-06 | -3.953480E-08 | 2.807140E-06 | -3.953480E-08 | 2.807140E-06 | -3.953480E-08 | 1.178925E-06 | 4.376060E-06 | -2.986280E-06 | 1.602630E-05 |
| x^2 y^2 | 1.943280E-08 | 1.444578E-06 | 1.943280E-08 | 1.443240E-06 | 1.943280E-08 | 1.443240E-06 | 1.943280E-08 | 1.444578E-06 | -2.270724E-05 | -1.955208E-05 | 2.835180E-05 |
| x^0 y^4 | 1.805160E-08 | -1.597950E-07 | 1.805160E-08 | 5.123780E-06 | 1.805160E-08 | 5.123780E-06 | 1.805160E-08 | -1.597950E-07 | 7.949500E-06 | -5.404200E-06 | 1.753500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.044 | -0.044 | 0 | 0 | decenter first |
| 4 | 0 | -1.3664662 | 25.282 | 0 | 0 | decenter first |
| 6 | 0 | -2.9006531 | -25.282 | 0 | 0 | decenter first |
| 8 | 0 | 20.864911 | -24.449 | 0 | 0 | decenter first |
| 10 | 0 | -13.500366 | 24.449 | 0 | 0 | decenter first |
| 12 | 0 | 20.864911 | -24.449 | 0 | 0 | decenter first |
| 14 | 0 | -13.500366 | 24.449 | 0 | 0 | decenter first |
| 16 | 0 | -1.3664662 | 25.282 | 0 | 0 | decenter first |
| 18 | 0 | -5.2034433 | 30.219 | 0 | 0 | decenter first |
| 20 | 0 | 1.7423489 | 1.016 | 0 | 0 | decenter first |
| 22 | 0 | 0.476591 | 0.545 | 0 | 0 | decenter first |
| 24 | 0 | 0.0001913 | -23.754 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.82 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.47 | printed | size of the display and 50 degrees over the diagonal |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The coefficient c14 of the shape FFS1 is printed -9.3785e-008. With it the picture is blurred by
  0.3 mm. With -9.3785e-010 the picture is sharp within 0.03 to 0.06 mm, and this is used. The
  exponent -011 would do as well.
- The middle ray meets the display plane at y = 0.85 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.030 to 0.082 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
