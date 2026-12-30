# Headset eyepiece with 7 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-1
- source: US7019909B2
- example: first numerical example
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
| 1 | sphere | infinity | 20.2390465 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -204.6392 | 11.8607069 | 1.5745 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -67.7133 | -19.8454561 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -204.6392 | 5.9209591 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -130.8385 | -8.9555584 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -204.6392 | 5.9209591 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -130.8385 | -8.9555584 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -204.6392 | 11.8607069 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -67.7133 | 2.1254413 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | 12.9947 | 7.8844373 | 1.5745 / 33.8 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | -122.7345 | -10.832574 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 11.5332 | -10.5758105 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | -4.0335 | -0.94887 | -4.0335 | -1.5093 | -4.0335 | -1.5093 | -4.0335 | -0.94887 | -0.69842 | -74.465 | -1.6588 |
| x^0 y^1 | 4.022000E-06 | -8.493800E-06 | 4.022000E-06 | -1.750860E-06 | 4.022000E-06 | -1.750860E-06 | 4.022000E-06 | -8.493800E-06 | 3.463600E-04 | -6.592200E-05 | -4.761400E-04 |
| x^2 y^0 | -6.666052E-04 | -4.201043E-04 | -6.666052E-04 | -3.312653E-04 | -6.666052E-04 | -3.312653E-04 | -6.666052E-04 | -4.201043E-04 | 0.00349513 | -8.590588E-04 | -0.00232219 |
| x^0 y^2 | 4.798015E-04 | 9.057849E-04 | 4.798015E-04 | 7.564140E-04 | 4.798015E-04 | 7.564140E-04 | 4.798015E-04 | 9.057849E-04 | -0.00508747 | -8.982040E-04 | 0.00755904 |
| x^2 y^1 | 2.719800E-05 | -1.040700E-06 | 2.719800E-05 | 4.127529E-05 | 2.719800E-05 | 4.127529E-05 | 2.719800E-05 | -1.040700E-06 | -6.877590E-04 | 1.624560E-04 | 4.859430E-04 |
| x^0 y^3 | -1.711000E-05 | 1.733450E-05 | -1.711000E-05 | -1.025671E-05 | -1.711000E-05 | -1.025671E-05 | -1.711000E-05 | 1.733450E-05 | -4.634670E-04 | 7.769200E-05 | 7.902990E-04 |
| x^4 y^0 | 1.984040E-08 | -5.496350E-07 | 1.984040E-08 | 5.536782E-08 | 1.984040E-08 | 5.536782E-08 | 1.984040E-08 | -5.496350E-07 | -1.121728E-06 | 3.649120E-05 | -5.221520E-05 |
| x^2 y^2 | -2.952960E-08 | 4.521300E-07 | -2.952960E-08 | -1.250112E-06 | -2.952960E-08 | -1.250112E-06 | -2.952960E-08 | 4.521300E-07 | -7.860883E-05 | 1.168320E-05 | -4.517760E-05 |
| x^0 y^4 | 3.752600E-08 | 1.198045E-06 | 3.752600E-08 | 3.763598E-07 | 3.752600E-08 | 3.763598E-07 | 3.752600E-08 | 1.198045E-06 | -7.766253E-05 | -4.835200E-06 | -2.825680E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 28.5260037 | -4.593 | 0 | 0 | decenter first |
| 4 | 0 | -21.9191237 | 24.359 | 0 | 0 | decenter first |
| 6 | 0 | 15.0758823 | -24.359 | 0 | 0 | decenter first |
| 8 | 0 | 7.8309522 | -28.72 | 0 | 0 | decenter first |
| 10 | 0 | -4.0223801 | 28.72 | 0 | 0 | decenter first |
| 12 | 0 | 7.8309522 | -28.72 | 0 | 0 | decenter first |
| 14 | 0 | -4.0223801 | 28.72 | 0 | 0 | decenter first |
| 16 | 0 | -21.9191237 | 24.359 | 0 | 0 | decenter first |
| 18 | 0 | -11.2866088 | 41.25 | 0 | 0 | decenter first |
| 20 | 0 | 2.6769596 | -40.945 | 0 | 0 | decenter first |
| 22 | 0 | -4.1289687 | -10.668 | 0 | 0 | decenter first |
| 24 | 0 | -0.0000635 | -21.898 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.25 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.19 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 0.75 | deg | 0.1 | printed | below the table |
| beta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 51.9306 | deg | 0.1 | printed | below the table |
| alpha | angle between the middle ray before and after the mirror, at surface 7 of the patent | field (0, 0) | 50.5154 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = -13.13 in the axes of this plane. The middle of
  the picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.049 to 0.244 mm (rms diameter).
- This is not very sharp. No single misprint was found that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
