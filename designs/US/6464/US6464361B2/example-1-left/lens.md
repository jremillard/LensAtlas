# Eyepiece for a head-worn display with freeform prisms, 11.09 mm

- lens: US6464361B2/example-1-left
- source: US6464361B2
- example: Example 1, optical path for the left eye, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 11.09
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
- Image: surface 27, plane.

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
| 9 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 2.0002495 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 11.9961535 | 1.5254 / 56.2 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -14.1421356 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -20.0284003 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -23.2869682 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 6.6424393 | mirror | mirror inside the prism, surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -10.5396406 | mirror | mirror inside the prism, surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | -1.6811889 | air | surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.247700E-07 | 5.989000E-10 |
| 7 | 0 | -5.247700E-07 | 5.989000E-10 |

| term | surface 5 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0090776 | -2.522000E-04 | 0.054743 | 0.0085196 | -3.584100E-04 | -0.0054682 | 0.0042147 | -0.0018195 |
| x^0 y^2 | -0.008802 | -0.0056446 | 0.030681 | 0.0035633 | 5.757600E-04 | -0.0084242 | 0.0066151 | -6.690100E-05 |
| x^3 y^0 |  |  |  | 2.975900E-05 | -1.802900E-04 | -1.100600E-04 | -6.466600E-08 |  |
| x^2 y^1 | 2.486200E-05 | 6.982800E-05 |  |  |  |  |  |  |
| x^1 y^2 |  |  |  | -1.438800E-04 | -9.196400E-05 | -6.033400E-05 | 5.528800E-05 |  |
| x^0 y^3 | 4.519200E-05 | -2.890500E-05 |  |  |  |  |  |  |
| x^4 y^0 | -1.113800E-06 | 7.793100E-06 |  |  |  |  |  |  |
| x^2 y^2 | -2.239300E-06 | 1.152100E-05 |  |  |  |  |  |  |
| x^0 y^4 | -1.498000E-06 |  |  |  |  |  |  |  |
| x^4 y^1 | 6.256400E-09 | -5.384100E-08 |  |  |  |  |  |  |
| x^2 y^3 | 7.388800E-08 | -2.028800E-06 |  |  |  |  |  |  |
| x^0 y^5 | 4.991200E-08 |  |  |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.22 | -18.61 | 0 | 0 | decenter first |
| 4 | 0 | -9.5057192 | 31.08 | 0 | 0 | decenter first |
| 6 | 0 | 3.8888269 | -31.08 | 0 | 0 | decenter first |
| 8 | 0 | 9.0518308 | -66.95 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 27.86 | 0 | 180 | decenter first |
| 12 | 0 | 0.0013747 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0002045 | 0 | -45 | 0 | decenter first |
| 16 | 14.1421356 | 0 | -145.724504 | 39.5682581 | 66.532849 | decenter first |
| 18 | 9.657414 | -0.0059555 | 180 | 0 | -180 | decenter first |
| 20 | -11.2222819 | 0 | 0 | 70.73 | 0 | decenter first |
| 22 | 6.6424393 | 0.0004567 | 63.9968663 | 23.673621 | -39.4590383 | decenter first |
| 24 | 0 | 16.9868913 | 34.6 | 0 | 0 | decenter first |
| 26 | 0 | -0.0019553 | 0 | 0 | 90 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.062 | printed | place of the image in the table |
| height_x | image height in x | (17.5, 0) | 4.45 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 13.3) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.024 to
  0.181 mm (rms diameter).
- Focal length: the patent prints none for this example. 11.09 mm was traced with a ray close to
  the axial ray (in y it is 14.16 mm).
- A face that is used more than once has a row for each pass.
- The patent prints the tables for the two eyes one after the other, with the same free curved
  faces. Where the two copies differ, the picture decides: free-form surface 1 has C_11 =
  -1.1138e-06, C_13 = -2.2393e-06 and C_15 = -1.4980e-06, surface 2 has C_19 = -2.0288e-06. C_7 of
  surface 7 is printed with both signs, and it is too small to matter; -6.4666e-08 is used. With
  these numbers both eyes see a sharp picture.
- In several tables the second term, after C_4, is printed as C_8. It is C_6 (y²), as in the other
  tables.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
