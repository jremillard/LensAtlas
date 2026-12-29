# Viewer with a Fresnel mirror and a freeform prism, 35.69 mm

- lens: US6900951B2/example-2
- source: US6900951B2
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 35.69
- half_field_deg: 3.5
- wavelength_um: 0.58756
- reading: AI

## Description

A viewer in two parts. A plastic prism with free curved faces throws an enlarged picture of a
small reflecting display into the air, and a flat Fresnel mirror 40 cm in front of the eye works
as the magnifier. The table runs backwards, from the eye to the display. By Olympus, from the
patent "Display optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg as (x, y): (0, 0), (0, 2.1), (0, -2.1), (2.8, 0), (2.8, 2.1), (2.8,
  -2.1), (-2.8, 0), (-2.8, 2.1), (-2.8, -2.1).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 400 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 2 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -133.19 | -2 | mirror | mirror inside the prism, Fresnel surface, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -42.96 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -9.0978853 | 1.5254 / 56.2 | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 7.2529718 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -8.5933229 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -0.9905369 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.64555 | 3.384100E-07 | -2.631900E-11 | 2.516500E-15 |

| term | surface 2 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.919400E-04 | -1.919400E-04 | 0.021106 | 0.0079132 | -0.022791 | 0.026541 |
| x^0 y^2 | -0.001 | -0.001 | -0.0532 | -0.020184 | -0.031161 | -0.029069 |
| x^3 y^0 |  |  | 3.783900E-04 | -1.639900E-04 | -5.829100E-05 | -7.586500E-04 |
| x^2 y^1 | -3.251300E-06 | -3.251300E-06 | -0.0069686 | -0.0023055 | -0.0013962 | -0.0018137 |
| x^1 y^2 |  |  | -1.175100E-05 | -7.466900E-04 | -1.597900E-04 | -0.0015343 |
| x^0 y^3 | 7.241400E-06 | 7.241400E-06 | -0.0027197 | -0.0019296 | -7.769300E-04 | 9.123800E-04 |
| x^4 y^0 | 7.438200E-08 | 7.438200E-08 |  | 2.840100E-04 | 1.083600E-04 |  |
| x^2 y^2 | 1.878300E-07 | 1.878300E-07 |  | 3.063900E-04 | 1.238400E-04 |  |
| x^0 y^4 |  |  |  | 5.061600E-05 | 3.751200E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -32.78 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 32.78 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -36.05 | -18.27 | -0.3 | 0 | decenter first |
| 9 | -0.0276366 | -2.1986858 | -37.3704853 | -2.8715967 | 0.182358 | decenter first |
| 11 | -0.3770592 | 3.2035803 | -39.9843094 | -0.1176095 | 1.9997447 | decenter first |
| 13 | -0.4953069 | -2.4702981 | -24.1166016 | -9.5398736 | 1.0433428 | decenter first |
| 15 | -0.3605443 | 0.2326898 | 0.1603415 | 6.4999541 | -4.142986 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (2.8, 0) | 1.95 | mm | 0.098 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 2.1) | 1.45 | mm | 0.12 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.029 to
  0.064 mm (rms diameter).
- Focal length: the patent prints none for this example. 35.69 mm was traced with a ray close to
  the axial ray (in y it is 42.73 mm).
- A face that is used more than once has a row for each pass.
- Fields: the patent prints a full angle of 20 x 15 degrees for the picture. The light from the
  whole display, 3.9 mm x 2.9 mm, passes the middle of the pupil within 2.8 and 2.1 degrees in
  this table, so these are the fields here. It is not clear how the patent counts its angle.
- The mirror is flat with fine grooves. Its row has the curve that gives the slopes of the
  grooves. The light meets it at the flat vertex plane. Traced this way the light falls on the
  middle of the display within 0.01 mm; as a really curved mirror it would miss it by 0.3 mm.
- The picture is thrown to a place 40 cm from the eye, which the patent gives as the distance of
  the exit pupil from the picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
