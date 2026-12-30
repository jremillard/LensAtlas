# Headset eyepiece with 8 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-7
- source: US7019909B2
- example: seventh numerical example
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
- Stop: surface 1, diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.4980685 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 9855.0949 | 10.1969765 | 1.5745 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -90.2393 | -9.3037747 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 9855.0949 | 14.4770148 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -247.746 | -21.7176057 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 9855.0949 | 14.4770148 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -247.746 | -21.7176057 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | 9855.0949 | 10.1969765 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -90.2393 | 2.9451871 | 1.5745 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | -147.7216 | -10.8712796 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | 52.0263 | 20.8441152 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | -147.7216 | 11.349323 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | -1.2303E-04 | -2.567 | -1.2303E-04 | -33.876 | -1.2303E-04 | -33.876 | -1.2303E-04 | -2.567 | -0.8092 | 2.2928 | -0.8092 |
| x^0 y^1 | -3.024600E-06 | -4.527600E-05 | -3.024600E-06 | 7.374200E-06 | -3.024600E-06 | 7.374200E-06 | -3.024600E-06 | -4.527600E-05 | -1.995540E-06 | 8.970800E-05 | -1.995540E-06 |
| x^2 y^0 | -5.528573E-04 | 0.0011707 | -5.528573E-04 | -0.00112781 | -5.528573E-04 | -0.00112781 | -5.528573E-04 | 0.0011707 | 0.00228673 | 0.00582185 | 0.00228673 |
| x^0 y^2 | 2.785180E-04 | 9.582363E-04 | 2.785180E-04 | 4.735466E-04 | 2.785180E-04 | 4.735466E-04 | 2.785180E-04 | 9.582363E-04 | -0.00140802 | -6.413974E-04 | -0.00140802 |
| x^2 y^1 | -1.757910E-05 | 7.297200E-05 | -1.757910E-05 | -7.596630E-05 | -1.757910E-05 | -7.596630E-05 | -1.757910E-05 | 7.297200E-05 | -2.711769E-05 | -1.193238E-04 | -2.711769E-05 |
| x^0 y^3 | 1.190890E-05 | 6.622800E-05 | 1.190890E-05 | 1.057370E-05 | 1.190890E-05 | 1.057370E-05 | 1.190890E-05 | 6.622800E-05 | 1.303031E-05 | -1.396414E-04 | 1.303031E-05 |
| x^4 y^0 | 8.585400E-08 | 1.489382E-06 | 8.585400E-08 | -5.420120E-07 | 8.585400E-08 | -5.420120E-07 | 8.585400E-08 | 1.489382E-06 | 8.722756E-07 | 7.840360E-06 | 8.722756E-07 |
| x^2 y^2 | -1.363320E-07 | -5.571000E-07 | -1.363320E-07 | 7.231920E-07 | -1.363320E-07 | 7.231920E-07 | -1.363320E-07 | -5.571000E-07 | -3.538632E-06 | -1.065528E-05 | -3.538632E-06 |
| x^0 y^4 | 2.521180E-07 | 8.577580E-07 | 2.521180E-07 | 7.107080E-07 | 2.521180E-07 | 7.107080E-07 | 2.521180E-07 | 8.577580E-07 | 7.995724E-07 | -2.227640E-06 | 7.995724E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.1529983 | -1.459 | 0 | 0 | decenter first |
| 4 | 0 | -0.1874792 | 25.235 | 0 | 0 | decenter first |
| 6 | 0 | -4.1777093 | -25.235 | 0 | 0 | decenter first |
| 8 | 0 | 20.9822625 | -23.819 | 0 | 0 | decenter first |
| 10 | 0 | -13.3485916 | 23.819 | 0 | 0 | decenter first |
| 12 | 0 | 20.9822625 | -23.819 | 0 | 0 | decenter first |
| 14 | 0 | -13.3485916 | 23.819 | 0 | 0 | decenter first |
| 16 | 0 | -0.1874792 | 25.235 | 0 | 0 | decenter first |
| 18 | 0 | 3.3461555 | -26.423 | 0 | 0 | decenter first |
| 20 | 0 | -30.3948684 | -20.539 | 0 | 0 | decenter first |
| 22 | 0 | 24.6486431 | 20.539 | 0 | 0 | decenter first |
| 24 | 0 | -0.0001293 | 11.4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.25 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.49 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 9.4 | deg | 0.1 | printed | below the table |
| beta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 46.104 | deg | 0.1 | printed | below the table |
| alpha | angle between the middle ray before and after the mirror, at surface 7 of the patent | field (0, 0) | 64.2839 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- A misprint in the shape of FFS4: c11 is printed "-10037e-005" and read as
  -1.0037e-005, as in FFS6, which is the same surface.
- The middle ray meets the display plane at y = -28.06 in the axes of this plane. The middle of
  the picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.083 to 0.147 mm (rms diameter).
- This is not very sharp. The radii, distances and angles that the patent prints for the middle
  ray agree with the trace.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- The conic constant c1 of the shape FFS1 is printed -1.2303e-004. For a surface this flat it may
  mean -1.2303e+004, but both give the same sharpness, so it is kept as printed.
