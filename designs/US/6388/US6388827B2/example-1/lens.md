# Eyepiece for a head-worn display with freeform prisms, 14.82 mm

- lens: US6388827B2/example-1
- source: US6388827B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 14.82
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
| 15 | XY polynomial | infinity | -17.1526482 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -30.6219264 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 2.9988197 | air | surface 10 in the patent |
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
| x^2 y^0 | -0.0090776 | -2.522000E-04 | 0.019404 | -1.923700E-04 | 1.267200E-04 | -0.011656 | -0.010509 |
| x^0 y^2 | -0.008802 | -0.0056446 | 0.028879 | 6.662600E-04 | 2.949300E-04 | -0.01201 | -0.020232 |
| x^3 y^0 |  |  |  | 5.563500E-06 | -1.254400E-04 | -4.616400E-06 |  |
| x^2 y^1 | 2.486200E-05 | 6.982800E-05 |  |  |  |  |  |
| x^1 y^2 |  |  |  | 3.891200E-05 | -2.550400E-04 | 4.961800E-06 |  |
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
| 14 | 14.1421356 | 0 | -123.5940903 | 28.9560026 | 53.9135956 | decenter first |
| 16 | 18.253404 | 0.0018329 | 180 | 38.22 | -180 | decenter first |
| 18 | -5.7984241 | 0.0016284 | 180 | 4.99 | 180 | decenter first |
| 20 | 0 | -0.0089601 | 0 | 0 | 0 | decenter first |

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
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.028 to
  0.086 mm (rms diameter).
- Focal length: the patent prints none for this example. 14.82 mm was traced with a ray close to
  the axial ray (in y it is 13.83 mm).
- A face that is used more than once has a row for each pass.
- The patent prints the second term of free-form surface 6 as C_8. In all other examples and on
  all other surfaces C_6 follows C_4, and only as C_6 (y²) does the picture get sharp (0.09 mm
  instead of 5 mm). So C_6 is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- The prism turns the picture by 90 degrees: a field along x ends along the y axis of the last
  surface. So the two printed heights are compared as distances from the middle.
