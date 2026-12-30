# Headset eyepiece with 5 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-10
- source: US7019909B2
- example: tenth numerical example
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
five reflections in all, and passes the same faces several times. A second small block sits next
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
- Stop: surface 1, diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.0006736 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -247.2785 | 11.6758252 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -67.1042 | -11.5933527 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -247.2785 | 22.2950094 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -111.3783 | -29.9616538 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -247.2785 | 11.6758252 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -67.1042 | 0.5758136 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | 15.9216 | 13.3651307 | 1.5709 / 33.8 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -42.775 | -9.2518805 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | 26.4519 | -6.1887754 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|---|
| K | 42.201 | 0.68375 | 42.201 | -2.3229 | 42.201 | 0.68375 | -1.0391 | -8.1246 | 2.7242 |
| x^0 y^1 | 8.773200E-06 | -1.267520E-06 | 8.773200E-06 | 1.632000E-05 | 8.773200E-06 | -1.267520E-06 | 2.189000E-04 | 6.419400E-05 | -1.431380E-04 |
| x^2 y^0 | -0.00135704 | 3.941651E-04 | -0.00135704 | -9.754235E-04 | -0.00135704 | 3.941651E-04 | -0.0138425 | -0.0018988 | -0.00916357 |
| x^0 y^2 | -0.00134241 | 1.150613E-04 | -0.00134241 | -0.00125627 | -0.00134241 | 1.150613E-04 | -0.0182288 | -8.304046E-04 | -0.0140627 |
| x^2 y^1 | -1.007238E-04 | -6.418872E-05 | -1.007238E-04 | -9.015000E-06 | -1.007238E-04 | -6.418872E-05 | -1.960260E-04 | -1.024749E-04 | 0.00244209 |
| x^0 y^3 | 1.602820E-05 | 2.393128E-05 | 1.602820E-05 | -2.963500E-05 | 1.602820E-05 | 2.393128E-05 | -3.724580E-04 | -9.422970E-05 | -5.277530E-04 |
| x^4 y^0 | 5.694650E-07 | 7.547050E-07 | 5.694650E-07 | 2.247992E-07 | 5.694650E-07 | 7.547050E-07 | -5.511200E-05 | 1.631680E-06 | 5.237290E-05 |
| x^2 y^2 | 6.995700E-07 | 1.270986E-06 | 6.995700E-07 | -1.720954E-06 | 6.995700E-07 | 1.270986E-06 | -2.172552E-04 | -1.322544E-05 | 2.135274E-04 |
| x^0 y^4 | 4.352010E-07 | -1.468950E-07 | 4.352010E-07 | 3.688072E-07 | 4.352010E-07 | -1.468950E-07 | -1.053816E-04 | -6.816320E-06 | 1.120193E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.2730394 | 3.345 | 0 | 0 | decenter first |
| 4 | 0 | -2.2574863 | 23.812 | 0 | 0 | decenter first |
| 6 | 0 | -2.6486436 | -23.812 | 0 | 0 | decenter first |
| 8 | 0 | 20.0814954 | -45.11 | 0 | 0 | decenter first |
| 10 | 0 | 1.622716 | 45.11 | 0 | 0 | decenter first |
| 12 | 0 | -2.2574863 | 23.812 | 0 | 0 | decenter first |
| 14 | 0 | -6.224772 | 14.12 | 0 | 0 | decenter first |
| 16 | 0 | -3.4558033 | -3.123 | 0 | 0 | decenter first |
| 18 | 0 | -8.9312376 | -38.874 | 0 | 0 | decenter first |
| 20 | 0 | 6.246189 | 31.073 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.25 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 1 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 8.3 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The first example of US7012756B2 is the same lens with two misprints, in c13 of FFS5 and in the
  place of the display.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.014 to 0.067 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
