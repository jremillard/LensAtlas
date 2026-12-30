# Headset eyepiece with 7 reflections in freeform prisms, 50 degrees over the diagonal

- lens: US7019909B2/example-6
- source: US7019909B2
- example: sixth numerical example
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
- Stop: surface 1, diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.6), (0, -15.6), (20.4, 0), (20.4, 15.6),
  (20.4, -15.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: the display, the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.7252214 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -142.5869 | 10.0446259 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -72.1903 | -7.358687 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -142.5869 | 20.6702954 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -144.4084 | -30.1822985 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -142.5869 | 20.6702954 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | -144.4084 | -30.1822985 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -142.5869 | 10.0446259 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -72.1903 | 1.9259895 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | 13.9179 | 12.6679977 | 1.5709 / 33.8 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | -73.1488 | -15.0758336 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | 12.9591 | -7.3705138 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | -9.2194 | -3.2599 | -9.2194 | -0.58619 | -9.2194 | -0.58619 | -9.2194 | -3.2599 | -1.0752 | 6.0769 | -1.4085 |
| x^0 y^1 | 1.799620E-06 | -3.188400E-05 | 1.799620E-06 | 1.625980E-05 | 1.799620E-06 | 1.625980E-05 | 1.799620E-06 | -3.188400E-05 | 5.448400E-04 | 2.253800E-05 | -3.474600E-05 |
| x^2 y^0 | -0.00255124 | -8.117715E-04 | -0.00255124 | -0.00310035 | -0.00255124 | -0.00310035 | -0.00255124 | -8.117715E-04 | -0.0125834 | -0.00171771 | -0.00573242 |
| x^0 y^2 | 0.00166517 | 0.00219209 | 0.00166517 | 0.00301088 | 0.00166517 | 0.00301088 | 0.00166517 | 0.00219209 | -0.0249265 | -0.00134955 | 8.391283E-04 |
| x^2 y^1 | -5.670243E-05 | 2.991000E-06 | -5.670243E-05 | -3.504330E-05 | -5.670243E-05 | -3.504330E-05 | -5.670243E-05 | 2.991000E-06 | -9.000000E-07 | 4.824900E-05 | 3.706890E-04 |
| x^0 y^3 | 1.530157E-05 | 6.277100E-05 | 1.530157E-05 | -2.083850E-05 | 1.530157E-05 | -2.083850E-05 | 1.530157E-05 | 6.277100E-05 | -0.00108938 | -6.115900E-05 | -5.407100E-05 |
| x^4 y^0 | -1.243924E-07 | -8.520720E-07 | -1.243924E-07 | 1.192000E-08 | -1.243924E-07 | 1.192000E-08 | -1.243924E-07 | -8.520720E-07 | -9.289300E-06 | 1.431564E-05 | -2.243840E-05 |
| x^2 y^2 | -6.599928E-07 | -1.035936E-06 | -6.599928E-07 | -3.042000E-06 | -6.599928E-07 | -3.042000E-06 | -6.599928E-07 | -1.035936E-06 | -1.532562E-04 | 9.496800E-07 | -1.195848E-04 |
| x^0 y^4 | 3.963996E-07 | -4.034160E-07 | 3.963996E-07 | 2.912000E-06 | 3.963996E-07 | 2.912000E-06 | 3.963996E-07 | -4.034160E-07 | -1.120573E-04 | 9.636400E-07 | -5.117360E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -7.3579935 | -1.691 | 0 | 0 | decenter first |
| 4 | 0 | 3.4492348 | 27.189 | 0 | 0 | decenter first |
| 6 | 0 | -7.657771 | -27.189 | 0 | 0 | decenter first |
| 8 | 0 | 26.6186313 | -25.751 | 0 | 0 | decenter first |
| 10 | 0 | -14.9947158 | 25.751 | 0 | 0 | decenter first |
| 12 | 0 | 26.6186313 | -25.751 | 0 | 0 | decenter first |
| 14 | 0 | -14.9947158 | 25.751 | 0 | 0 | decenter first |
| 16 | 0 | 3.4492348 | 27.189 | 0 | 0 | decenter first |
| 18 | 0 | -7.5748311 | 22.6 | 0 | 0 | decenter first |
| 20 | 0 | 1.4994552 | -31.907 | 0 | 0 | decenter first |
| 22 | 0 | -8.6379861 | -23.344 | 0 | 0 | decenter first |
| 24 | 0 | 0.0006224 | 0.175 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | half of the picture on the display along x, x of the middle ray | field (20.4, 0) | 5 | mm | 0.25 | printed | size of the display and 50 degrees over the diagonal |
| y1 | half of the picture on the display along y, half the distance between the y of the two middle rays | fields (0, 15.6) and (0, -15.6) | 3.75 | mm | 0.72 | printed | size of the display and 50 degrees over the diagonal |
| theta | angle between the middle ray before and after the mirror, at surface 6 of the patent | field (0, 0) | 5.9 | deg | 0.1 | printed | below the table |
| beta | angle between the middle ray before and after the mirror, at surface 5 of the patent | field (0, 0) | 56.1752 | deg | 0.1 | printed | below the table |
| alpha | angle between the middle ray before and after the mirror, at surface 7 of the patent | field (0, 0) | 69.0473 | deg | 0.1 | printed | below the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.
- Radii of the surfaces, focal lengths and distances along the middle ray in the table after the
  prescription. The first ones agree with the trace.

## Notes

- The patent calls 50 degrees the horizontal angle of view. With the display of 10 x 7.5 mm the
  trace gives 40.8 x 31.2 degrees, which is 50 degrees over the diagonal. The fields here are for
  the edges of the display.
- The coefficient c5 of the shape FFS4 is printed 6.2101e+003 and read as 6.2101e-003. With it the
  angles and the distances agree with the printed ones and the picture is sharp.
- The middle ray meets the display plane at y = -8.16 in the axes of this plane. The middle of the
  picture is there.
- Check: light that fills the pupil was traced for all these fields. It meets on the display
  within 0.080 to 0.259 mm (rms diameter).
- This is not very sharp. No single misprint was found that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
