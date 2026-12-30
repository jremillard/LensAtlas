# Headset eyepiece with 4 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7012756B2/example-6
- source: US7012756B2
- example: sixth numerical example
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
four reflections in all, and passes the same faces several times. A second lens and a third sit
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
| 1 | sphere | infinity | 20.4529589 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -707.5753 | 16.4157198 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -95.9929 | -15.3384145 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -707.5753 | 22.841078 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -94.3252 | -36.5800575 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -707.5753 | 16.4158276 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -95.9929 | 4.4316829 | 1.5709 / 33.8 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -17.8208 | 0.8714432 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 13.2932 | 17.4149799 | 1.5709 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | -15.8583 | 6.7539109 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|---|
| K | -23.815 | -3.4702 | -23.815 | 2.475 | -23.815 | -3.4702 | -0.88735 | -0.77137 | -3.3293 |
| x^0 y^1 | 3.200600E-06 | 4.874800E-06 | 3.200600E-06 | -4.121000E-05 | 3.200600E-06 | 4.874800E-06 | -1.305940E-04 | 1.367880E-04 | -1.632760E-04 |
| x^2 y^0 | -0.00221435 | -0.0012925 | -0.00221435 | -1.838978E-04 | -0.00221435 | -0.0012925 | 0.00109718 | 0.00112888 | -0.011649 |
| x^0 y^2 | 0.00237959 | 8.730466E-04 | 0.00237959 | 0.00264769 | 0.00237959 | 8.730466E-04 | 0.00780514 | -0.00183508 | -0.0077701 |
| x^2 y^1 | -3.068550E-05 | 3.917580E-05 | -3.068550E-05 | 2.600700E-05 | -3.068550E-05 | 3.917580E-05 | 3.711300E-04 | -2.889210E-04 | -4.345200E-05 |
| x^0 y^3 | 3.827300E-06 | -2.280820E-05 | 3.827300E-06 | 7.375100E-05 | 3.827300E-06 | -2.280820E-05 | 1.374780E-04 | -1.772690E-04 | 3.410360E-04 |
| x^4 y^0 | -6.311850E-07 | 4.253680E-07 | -6.311850E-07 | 1.042380E-06 | -6.311850E-07 | 4.253680E-07 | 1.755020E-05 | -2.131360E-05 | 5.487870E-05 |
| x^2 y^2 | -8.486820E-07 | 8.238480E-07 | -8.486820E-07 | -5.792040E-06 | -8.486820E-07 | 8.238480E-07 | 8.606520E-05 | 4.165680E-05 | 1.317246E-04 |
| x^0 y^4 | -1.729700E-08 | -3.948800E-08 | -1.729700E-08 | 2.930380E-06 | -1.729700E-08 | -3.948800E-08 | 3.013260E-05 | -1.099200E-06 | 1.219171E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.7579978 | -3.09 | 0 | 0 | decenter first |
| 4 | 0 | -1.6563308 | 27.373 | 0 | 0 | decenter first |
| 6 | 0 | -6.0785901 | -27.373 | 0 | 0 | decenter first |
| 8 | 0 | 28.8311449 | -57.626 | 0 | 0 | decenter first |
| 10 | 0 | 3.8534599 | 57.626 | 0 | 0 | decenter first |
| 12 | 0 | -1.6543337 | 27.373 | 0 | 0 | decenter first |
| 14 | 0 | -13.7216113 | 31.944 | 0 | 0 | decenter first |
| 16 | 0 | 1.2148924 | 10.12 | 0 | 0 | decenter first |
| 18 | 0 | -0.2416276 | -8.537 | 0 | 0 | decenter first |
| 20 | 0 | -0.0172199 | -2.051 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.3 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.51 | printed | size of the display and 50 degrees over the diagonal |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = -0.37 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.031 to 0.067 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
