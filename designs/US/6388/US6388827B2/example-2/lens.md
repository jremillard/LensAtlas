# Eyepiece for a head-worn display with freeform prisms, 14.91 mm

- lens: US6388827B2/example-2
- source: US6388827B2
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 14.91
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. Two plastic prisms with free curved faces: the one in
front of the eye is the magnifier, the other one, in the middle of the face, makes a picture
between them and lets one display serve both eyes. The light leaves the plane of the drawing, so
nothing is symmetric. The table runs backwards, from the eye to the display. By Olympus, from the
patent "Image display apparatus having three-dimensionally decentered optical path".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3), (-17.5, 0), (-17.5, 13.3), (-17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.8 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -165.42 | 8.2371902 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.9618989 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -165.42 | 7.8385177 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.6562415 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 8.9942247 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -14.1421356 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 17.5826963 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -31.0098482 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -2.9934762 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.247700E-07 | 5.989000E-10 |
| 7 | 0 | -5.247700E-07 | 5.989000E-10 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0090776 | -2.522000E-04 | 0.018574 | -3.113100E-04 | -6.954900E-04 | -0.01177 | 0.0092318 |
| x^0 y^2 | -0.008802 | -0.0056446 | 0.027107 | 1.991000E-05 | -5.384700E-04 | -0.011966 | 0.020037 |
| x^3 y^0 |  |  |  | 3.953400E-06 | 9.176200E-05 | -8.615400E-06 |  |
| x^2 y^1 | 2.486200E-05 | 6.982800E-05 |  |  |  |  |  |
| x^1 y^2 |  |  |  | 1.366200E-05 | 1.571900E-04 | -1.203600E-05 |  |
| x^0 y^3 | 4.519200E-05 | -2.890500E-05 |  |  |  |  |  |
| x^4 y^0 | -1.113800E-06 | 7.793100E-06 |  |  |  |  |  |
| x^2 y^2 | -2.239300E-06 | 1.152100E-05 |  |  |  |  |  |
| x^0 y^4 | -1.498000E-06 |  |  |  |  |  |  |
| x^4 y^1 | 6.256400E-09 | 5.384100E-08 |  |  |  |  |  |
| x^2 y^3 | 7.388800E-08 | -2.028800E-06 |  |  |  |  |  |
| x^0 y^5 | 4.991200E-08 |  |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.22 | -18.61 | 0 | 0 | decenter first |
| 4 | 0 | -9.5057192 | 31.08 | 0 | 0 | decenter first |
| 6 | 0 | 3.8888269 | -31.08 | 0 | 0 | decenter first |
| 8 | 0 | 9.0518308 | -66.95 | 0 | 0 | decenter first |
| 10 | 0 | -1.398564 | 27.86 | 0 | 0 | decenter first |
| 12 | 0 | -0.0046316 | 0 | -45 | 0 | decenter first |
| 14 | 14.1421356 | 0 | -55.0273553 | -29.8206998 | 54.5901329 | decenter first |
| 16 | 17.7732436 | -0.0018329 | 0 | 37.24 | 0 | decenter first |
| 18 | 5.7578393 | -0.0016284 | 0 | 7.45 | 0 | decenter first |
| 20 | 0 | 0.0005075 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height of the chief ray, field in x | (17.5, 0) | 4.45 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height of the chief ray, field in y | (0, 13.3) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The coefficient of x^4 y^1 of free-form surface 2 is printed with a plus in examples 1 and 2 and
  with a minus in examples 3 and 4, though the prism is the same. The sign changes the light spots
  by less than 0.003 mm; it is kept as printed.
- The patent prints the coefficient of x^2 y^3 of free-form surface 2 as 2.0288e-06. With it the
  picture is not sharp. With -2.0288e-06 it is, and so this is used.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.026 to
  0.092 mm (rms diameter).
- Focal length: the patent prints none for this example. 14.91 mm was traced with a ray close to
  the axial ray (in y it is 13.51 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- The prism turns the picture by 90 degrees: a field along x ends along the y axis of the last
  surface. So the two printed heights are compared as distances from the middle.
