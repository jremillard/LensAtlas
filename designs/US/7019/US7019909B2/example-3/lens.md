# Headset eyepiece with 7 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-3
- source: US7019909B2
- example: third numerical example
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
- Stop: surface 1, diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 21.1750204 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -188.1895 | 12.5340331 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -91.505 | -12.6315773 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -188.1895 | 20.0836593 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -110.8056 | -26.8525303 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -188.1895 | 20.0836593 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -110.8056 | -26.8525303 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -188.1895 | 12.5340331 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -91.505 | 2.8206806 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | 14.5664 | 10.2376569 | 1.5709 / 33.8 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | -63.9341 | -13.9482048 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 14.1462 | -6.4736949 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0.38814 | -1.1898 | 0.38814 | -0.16682 | 0.38814 | -0.16682 | 0.38814 | -1.1898 | -0.83126 | 0.2449 | -0.55645 |
| x^0 y^1 | 4.902600E-07 | -9.320200E-06 | 4.902600E-07 | 2.467000E-07 | 4.902600E-07 | 2.467000E-07 | 4.902600E-07 | -9.320200E-06 | -3.148400E-05 | -2.282800E-05 | -0.002616 |
| x^2 y^0 | -9.892025E-05 | 1.006959E-04 | -9.892025E-05 | -1.972711E-04 | -9.892025E-05 | -1.972711E-04 | -9.892025E-05 | 1.006959E-04 | 9.641014E-04 | -0.00111217 | -0.00738258 |
| x^0 y^2 | 1.715400E-05 | -3.257361E-05 | 1.715400E-05 | -1.028710E-04 | 1.715400E-05 | -1.028710E-04 | 1.715400E-05 | -3.257361E-05 | -0.00357829 | -8.764098E-04 | -0.00923958 |
| x^2 y^1 | -5.589690E-06 | -4.638600E-06 | -5.589690E-06 | -4.860150E-06 | -5.589690E-06 | -4.860150E-06 | -5.589690E-06 | -4.638600E-06 | 2.407110E-04 | 3.259851E-05 | 0.00482133 |
| x^0 y^3 | 8.827100E-07 | 2.018660E-05 | 8.827100E-07 | 1.126650E-06 | 8.827100E-07 | 1.126650E-06 | 8.827100E-07 | 2.018660E-05 | -1.726900E-05 | 3.478983E-05 | 0.00362489 |
| x^4 y^0 | -5.798000E-11 | 4.746215E-07 | -5.798000E-11 | -1.126292E-07 | -5.798000E-11 | -1.126292E-07 | -5.798000E-11 | 4.746215E-07 | -5.691300E-06 | 1.954539E-06 | 3.394030E-04 |
| x^2 y^2 | -7.768500E-08 | 4.168950E-07 | -7.768500E-08 | 1.008936E-07 | -7.768500E-08 | 1.008936E-07 | -7.768500E-08 | 4.168950E-07 | -4.298340E-05 | -4.768500E-07 | 4.538940E-04 |
| x^0 y^4 | 2.285780E-09 | -1.400250E-08 | 2.285780E-09 | 6.057080E-08 | 2.285780E-09 | 6.057080E-08 | 2.285780E-09 | -1.400250E-08 | -6.063530E-05 | -2.147461E-06 | 1.980510E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.3840015 | 4.301 | 0 | 0 | decenter first |
| 4 | 0 | -2.8770888 | 23.743 | 0 | 0 | decenter first |
| 6 | 0 | -2.4130647 | -23.743 | 0 | 0 | decenter first |
| 8 | 0 | 20.4137136 | -25.134 | 0 | 0 | decenter first |
| 10 | 0 | -9.9506125 | 25.134 | 0 | 0 | decenter first |
| 12 | 0 | 20.4137136 | -25.134 | 0 | 0 | decenter first |
| 14 | 0 | -9.9506125 | 25.134 | 0 | 0 | decenter first |
| 16 | 0 | -2.8770888 | 23.743 | 0 | 0 | decenter first |
| 18 | 0 | -4.2946952 | 31.965 | 0 | 0 | decenter first |
| 20 | 0 | 8.394673 | -29.13 | 0 | 0 | decenter first |
| 22 | 0 | -12.7963934 | -13.615 | 0 | 0 | decenter first |
| 24 | 0 | -15.8532519 | 9.781 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.59 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.6 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 5.8 | deg | 0.1 | printed | below the table |
| beta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 42.3915 | deg | 0.1 | printed | below the table |
| alpha | angle between the middle ray before and after the mirror, at surface 7 of the patent | field (0, 0) | 52.1564 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = 15.02 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.089 to 0.322 mm (rms diameter).
- This is not very sharp. No single misprint was found that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
