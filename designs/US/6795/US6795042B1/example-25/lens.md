# Eyepiece for a head-worn display with freeform prisms, 25.38 mm

- lens: US6795042B1/example-25
- source: US6795042B1
- example: Example 25, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.38
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. Two plastic prisms with free curved faces: the one in
front of the eye is the magnifier, the other one, in the middle of the face, sends the light of
one display to both eyes. The table runs backwards, from the eye to the display. By Olympus, from
the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.96 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -142.3 | 7.8959315 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.6939947 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -142.3 | 4.6390037 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 22.485558 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 17.1015272 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 24.000638 | mirror | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -7.945900E-06 | 4.519300E-09 |
| 7 | 0 | -7.945900E-06 | 4.519300E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.015782 | -0.048446 | 0.016543 | -0.0042215 |
| x^0 y^2 | -0.0092595 | -0.0083829 | 0.00954 | 0.010692 |
| x^2 y^1 | 8.472000E-05 |  | -1.095300E-04 | -3.689600E-04 |
| x^0 y^3 | 4.524900E-05 |  | -1.858700E-05 | -2.525900E-04 |
| x^4 y^0 | 1.060200E-05 |  | 5.306200E-06 | 5.927700E-06 |
| x^2 y^2 | -8.749700E-06 |  | 7.999200E-06 | -1.351600E-05 |
| x^0 y^4 | -4.452500E-06 |  | 5.781600E-06 | -7.852000E-06 |
| x^4 y^1 | -5.896900E-08 |  |  |  |
| x^2 y^3 | 1.876000E-07 |  |  |  |
| x^0 y^5 | 1.283700E-07 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 11.67 | 1.41 | 0 | 0 | decenter first |
| 4 | 0 | -11.9293196 | 29.04 | 0 | 0 | decenter first |
| 6 | 0 | 6.596734 | -29.04 | 0 | 0 | decenter first |
| 8 | 0 | 7.0062718 | -35.36 | 0 | 0 | decenter first |
| 10 | 0 | 14.7946166 | 168.98 | 0 | 0 | decenter first |
| 12 | 0 | -7.0338302 | -141.42 | 0 | 0 | decenter first |
| 14 | 0 | -6.9946177 | 6.39 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.45 | mm | 0.23 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.242 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.38 mm was traced with a ray close to
  the axial ray (in y it is 23.46 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
