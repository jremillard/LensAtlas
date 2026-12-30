# Eyepiece for a head-worn display with freeform prisms, 13.59 mm

- lens: US6464361B2/example-3-right
- source: US6464361B2
- example: Example 3, optical path for the right eye, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 13.59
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
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.44 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -368.45 | 8.9062253 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.298102 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -368.45 | 11.5248865 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -48.92 | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 4.0029217 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 14.9951225 | 1.5254 / 56.2 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -30.5828107 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -24.6194873 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -34.5961401 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | even asphere | -30 | 2.0084798 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.558300E-07 | -1.514500E-10 |
| 7 | 0 | 4.558300E-07 | -1.514500E-10 |
| 9 | 0 | 2.966700E-06 | 0 |
| 21 | 0 | 4.213000E-05 | 0 |

| term | surface 5 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0074375 | 0.012113 | 0.0027585 | -0.0038824 | -0.0077644 |
| x^1 y^1 |  | 0.0043957 | -0.0022633 | -4.442300E-04 | -6.482600E-06 |
| x^0 y^2 | -0.0064478 | 0.0017363 | -0.0021496 | -0.003824 | -0.006015 |
| x^3 y^0 |  | -6.727400E-05 | -1.298000E-05 | 8.271200E-06 | 3.101100E-06 |
| x^2 y^1 | 3.685200E-05 |  | 2.435200E-05 | 1.935700E-05 | -1.697100E-05 |
| x^1 y^2 |  |  | 1.216400E-04 | 3.020500E-06 | 7.099300E-06 |
| x^0 y^3 | 3.826700E-05 |  | -1.480600E-04 | 2.733800E-05 | -2.227600E-05 |
| x^4 y^0 | 1.247700E-06 |  | -3.197800E-06 | 1.745000E-07 | 8.325700E-08 |
| x^3 y^1 |  |  | 3.408300E-06 | -1.857900E-07 | -3.122100E-07 |
| x^2 y^2 | 2.592900E-06 |  | 3.774400E-06 | 1.504700E-06 | -7.320800E-07 |
| x^1 y^3 |  |  | 3.467800E-05 | -1.032900E-06 | -4.509700E-07 |
| x^0 y^4 | 9.375300E-07 |  | 4.573100E-05 | 1.239800E-06 | -6.201800E-07 |
| x^5 y^0 |  |  | 1.917800E-07 | -8.573200E-09 | -3.226800E-09 |
| x^4 y^1 | 2.736500E-08 |  | 1.006000E-07 | 5.332300E-08 | 3.510700E-08 |
| x^3 y^2 |  |  | 1.918200E-07 | -1.621200E-07 | 9.647000E-09 |
| x^2 y^3 | 2.347500E-08 |  | 1.024200E-07 | 1.330300E-07 | 5.080400E-09 |
| x^0 y^5 | 4.512300E-08 |  | 3.901900E-06 | -1.793000E-08 | 2.064400E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.33 | -16.2 | 0 | 0 | decenter first |
| 4 | 0 | -9.3458468 | 28.67 | 0 | 0 | decenter first |
| 6 | 0 | 3.9271348 | -28.67 | 0 | 0 | decenter first |
| 8 | 0 | 12.1053167 | -65.18 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 29.42 | 0 | 0 | decenter first |
| 12 | 0 | -0.0042583 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0002112 | 10.53 | -45.99 | 17.57 | decenter first |
| 16 | 32.6644051 | -1.7560548 | 159.9505495 | 76.8239717 | 169.5789328 | decenter first |
| 18 | 12.2652275 | 7.9971706 | -148.9506377 | 32.9925626 | 40.870822 | decenter first |
| 20 | 2.0771398 | 8.44376 | -169.0770741 | -7.5097726 | 75.4968464 | decenter first |
| 22 | 0 | -0.002986 | 0 | 0 | 15.73 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (17.5, 0) | 4.45 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 13.3) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent has a second table for the left eye. It is the same lens turned by half a turn, so it
  has no file of its own.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.025 mm (rms diameter).
- Focal length: the patent prints none for this example. 13.59 mm was traced with a ray close to
  the axial ray (in y it is 15.04 mm).
- A face that is used more than once has a row for each pass.
- The patent prints the tables for the two eyes one after the other, with the same free curved
  faces. Where the two copies differ, the picture decides: free-form surface 2 has C_7 =
  -6.7274e-05, surface 3 has C_5 = -2.2633e-03 and C_13 = 3.7744e-06, surface 5 has C_4 =
  -7.7644e-03. C_18 of surface 4 is printed with both signs, and it is too small to matter;
  -1.6212e-07 is used. With these numbers both eyes see a sharp picture.
- In several tables the second term, after C_4, is printed as C_8. It is C_6 (y²), as in the other
  tables.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
