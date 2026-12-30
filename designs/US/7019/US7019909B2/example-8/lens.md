# Headset eyepiece with 8 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-8
- source: US7019909B2
- example: eighth numerical example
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
| 1 | sphere | infinity | 23.0303382 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -163.6302 | 13.5960027 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -74.5831 | -14.611965 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -163.6302 | 19.6092801 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -111.872 | -25.9167156 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -163.6302 | 19.6092801 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -111.872 | -25.9167156 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -163.6302 | 13.5960027 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -74.5831 | 2.1345967 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | 32.7675 | 1.899378 | 1.5709 / 33.8 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | 734.3017 | -14.324794 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 47.5264 | 24.2079045 | mirror | mirror inside the prism, surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | 734.3017 | 4.0073082 | air | surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 5.3885 | 0.010113 | 5.3885 | 0.1841 | 5.3885 | 0.1841 | 5.3885 | 0.010113 | -1.1352 | 335.55 | 0.0878 | 335.55 |
| x^0 y^1 | 7.856600E-06 | -1.769320E-05 | 7.856600E-06 | 1.112880E-06 | 7.856600E-06 | 1.112880E-06 | 7.856600E-06 | -1.769320E-05 | 3.015000E-04 | 2.008800E-06 | 1.801740E-05 | 2.008800E-06 |
| x^2 y^0 | -8.195330E-04 | 0.00110894 | -8.195330E-04 | -6.161766E-04 | -8.195330E-04 | -6.161766E-04 | -8.195330E-04 | 0.00110894 | -0.00458867 | -5.632850E-04 | 4.613572E-04 | -5.632850E-04 |
| x^0 y^2 | -5.337722E-04 | -8.489075E-06 | -5.337722E-04 | -6.230725E-04 | -5.337722E-04 | -6.230725E-04 | -5.337722E-04 | -8.489075E-06 | 0.0034669 | 2.646786E-04 | 8.148251E-05 | 2.646786E-04 |
| x^2 y^1 | 8.884800E-06 | 3.322800E-05 | 8.884800E-06 | 9.814680E-06 | 8.884800E-06 | 9.814680E-06 | 8.884800E-06 | 3.322800E-05 | -3.220980E-04 | 1.397310E-05 | -2.249310E-05 | 1.397310E-05 |
| x^0 y^3 | -1.867480E-05 | 2.431040E-05 | -1.867480E-05 | -5.497320E-06 | -1.867480E-05 | -5.497320E-06 | -1.867480E-05 | 2.431040E-05 | -4.956340E-04 | -8.675300E-06 | -2.853710E-05 | -8.675300E-06 |
| x^4 y^0 | -7.594600E-09 | 2.607900E-08 | -7.594600E-09 | -1.844400E-07 | -7.594600E-09 | -1.844400E-07 | -7.594600E-09 | 2.607900E-08 | -3.189600E-05 | 2.542170E-07 | -5.881760E-07 | 2.542170E-07 |
| x^2 y^2 | 1.491972E-07 | -4.755060E-07 | 1.491972E-07 | -7.428240E-07 | 1.491972E-07 | -7.428240E-07 | 1.491972E-07 | -4.755060E-07 | -6.259680E-05 | 1.122858E-06 | -1.328592E-06 | 1.122858E-06 |
| x^0 y^4 | -6.196020E-08 | -3.086490E-07 | -6.196020E-08 | -8.358080E-07 | -6.196020E-08 | -8.358080E-07 | -6.196020E-08 | -3.086490E-07 | -4.039840E-05 | 5.160090E-07 | 2.314240E-07 | 5.160090E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.7169906 | 1.59 | 0 | 0 | decenter first |
| 4 | 0 | -5.3826945 | 23.799 | 0 | 0 | decenter first |
| 6 | 0 | -0.5613995 | -23.799 | 0 | 0 | decenter first |
| 8 | 0 | 18.8925141 | -26.069 | 0 | 0 | decenter first |
| 10 | 0 | -8.3531317 | 26.069 | 0 | 0 | decenter first |
| 12 | 0 | 18.8925141 | -26.069 | 0 | 0 | decenter first |
| 14 | 0 | -8.3531317 | 26.069 | 0 | 0 | decenter first |
| 16 | 0 | -5.3826945 | 23.799 | 0 | 0 | decenter first |
| 18 | 0 | 1.2174856 | 22.732 | 0 | 0 | decenter first |
| 20 | 0 | 4.4616245 | -39.992 | 0 | 0 | decenter first |
| 22 | 0 | -23.7431645 | -29.705 | 0 | 0 | decenter first |
| 24 | 0 | 13.5246051 | 29.705 | 0 | 0 | decenter first |
| 26 | 0 | -11.2099823 | -30.447 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.25 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.67 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 3.7 | deg | 0.1 | printed | below the table |
| beta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 37.9623 | deg | 0.1 | printed | below the table |
| alpha | angle between the middle ray before and after the mirror, at surface 7 of the patent | field (0, 0) | 43.7916 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The coefficient c10 of the shape FFS4 is printed "-1.5075e-00", without its last digit. It is
  read as -1.5075e-004, as in the fourth example of US7012756B2, which is the same lens.
- The middle ray meets the display plane at y = -9.24 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.011 to 0.110 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
