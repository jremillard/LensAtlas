# Headset eyepiece with 8 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7012756B2/example-9
- source: US7012756B2
- example: ninth numerical example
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
| 1 | sphere | infinity | 25.2839805 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 2170.5726 | 9.6669293 | 1.5745 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -81.7957 | -9.2458665 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 2170.5728 | 13.9039095 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -281.4465 | -21.7382321 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 2170.5726 | 13.9039095 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -281.4465 | -21.7382321 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | 2170.5726 | 9.6669293 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -81.7957 | 3.8046765 | 1.5745 / 33.8 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | -90.5119 | -10.5134073 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | 76.4135 | 21.2423203 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | -90.5119 | 12.6990171 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 1925.3 | -0.17103 | 1925.3 | -135.75 | 1925.3 | -135.75 | 1925.3 | -0.17103 | 0.60708 | -5.872 | 0.60708 |
| x^0 y^1 | 7.770000E-07 | -1.786540E-05 | 7.770000E-07 | -1.472760E-05 | 7.770000E-07 | -1.472760E-05 | 7.770000E-07 | -1.786540E-05 | -2.303800E-06 | -9.076200E-06 | -2.303800E-06 |
| x^2 y^0 | -3.216628E-05 | 8.927489E-04 | -3.216628E-05 | -1.875956E-05 | -3.216628E-05 | -1.875956E-05 | -3.216628E-05 | 8.927489E-04 | -2.047657E-04 | 0.00321162 | -2.047657E-04 |
| x^0 y^2 | 1.100513E-04 | -2.291367E-04 | 1.100513E-04 | -1.280527E-04 | 1.100513E-04 | -1.280527E-04 | 1.100513E-04 | -2.291367E-04 | -1.242697E-04 | -2.080944E-04 | -1.242697E-04 |
| x^2 y^1 | -9.100800E-06 | 3.432570E-05 | -9.100800E-06 | -2.608260E-05 | -9.100800E-06 | -2.608260E-05 | -9.100800E-06 | 3.432570E-05 | 3.857670E-05 | 1.068003E-04 | 3.857670E-05 |
| x^0 y^3 | 1.479600E-06 | 2.428890E-05 | 1.479600E-06 | 3.814940E-05 | 1.479600E-06 | 3.814940E-05 | 1.479600E-06 | 2.428890E-05 | -8.251300E-06 | -1.744770E-05 | -8.251300E-06 |
| x^4 y^0 | 5.185200E-09 | 9.148570E-07 | 5.185200E-09 | -1.080432E-06 | 5.185200E-09 | -1.080432E-06 | 5.185200E-09 | 9.148570E-07 | 4.630240E-07 | 4.076000E-07 | 4.630240E-07 |
| x^2 y^2 | -1.888944E-07 | 2.793540E-07 | -1.888944E-07 | -2.569440E-07 | -1.888944E-07 | -2.569440E-07 | -1.888944E-07 | 2.793540E-07 | -4.228488E-06 | -3.603600E-06 | -4.228488E-06 |
| x^0 y^4 | 2.442440E-08 | -2.776230E-07 | 2.442440E-08 | 2.014368E-06 | 2.442440E-08 | 2.014368E-06 | 2.442440E-08 | -2.776230E-07 | 6.043280E-07 | -2.366880E-06 | 6.043280E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.1450001 | -0.327 | 0 | 0 | decenter first |
| 4 | 0 | -1.0681207 | 24.379 | 0 | 0 | decenter first |
| 6 | 0 | -3.0173427 | -24.379 | 0 | 0 | decenter first |
| 8 | 0 | 22.3630269 | -23.77 | 0 | 0 | decenter first |
| 10 | 0 | -14.8617946 | 23.77 | 0 | 0 | decenter first |
| 12 | 0 | 22.3630269 | -23.77 | 0 | 0 | decenter first |
| 14 | 0 | -14.8617946 | 23.77 | 0 | 0 | decenter first |
| 16 | 0 | -1.0681207 | 24.379 | 0 | 0 | decenter first |
| 18 | 0 | 4.332786 | -29.903 | 0 | 0 | decenter first |
| 20 | 0 | -31.1146951 | -21.63 | 0 | 0 | decenter first |
| 22 | 0 | 25.0483495 | 21.63 | 0 | 0 | decenter first |
| 24 | 0 | -0.0005723 | 17.141 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.69 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.84 | printed | size of the display and 50 degrees over the diagonal |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The middle ray meets the display plane at y = -26.72 in the axes of this plane. The middle of
  the picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.118 to 0.334 mm (rms diameter).
- This is not very sharp. No single misprint was found that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
