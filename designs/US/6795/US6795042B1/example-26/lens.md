# Eyepiece for a head-worn display with freeform prisms, 25.31 mm

- lens: US6795042B1/example-26
- source: US6795042B1
- example: Example 26, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.31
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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.45 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 16.1989878 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -13.808623 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -6.972673 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -24.096075 | 1.5254 / 56.2 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 18.0653039 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 7.7 | air | surface 7 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0062629 | -0.013276 | -0.021469 | -0.11648 | 0.019541 | 0.019172 |
| x^0 y^2 | 3.379600E-04 | -0.0094693 | -0.033694 | -0.040332 | 0.016255 | 0.032175 |
| x^2 y^1 | 3.966600E-04 | -8.472500E-05 | -0.0016179 | -0.0011348 | -1.051600E-05 |  |
| x^0 y^3 | -1.258100E-04 | -1.349900E-04 | -0.0032678 | 0.001993 | -5.599100E-05 |  |
| x^4 y^0 | 2.615800E-06 | -2.910200E-06 | -7.989900E-05 | 8.357900E-04 | 4.552600E-06 | 9.640100E-05 |
| x^2 y^2 | 3.290600E-05 | -2.011200E-06 | -1.750500E-04 | 8.059500E-04 | 1.274300E-05 | -2.695100E-05 |
| x^0 y^4 | 1.450100E-06 | -2.458900E-06 | -3.564700E-04 | 9.992500E-04 | 3.839400E-06 | -1.644000E-04 |
| x^4 y^1 |  | -4.424400E-09 |  |  |  |  |
| x^2 y^3 |  | -4.832800E-08 |  |  |  |  |
| x^0 y^5 |  | -1.814300E-08 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 13.66 | 0 | 0 | decenter first |
| 4 | 0 | 2.5373201 | 20.17 | 0 | 0 | decenter first |
| 6 | 0 | 7.6710841 | 16.63 | 0 | 0 | decenter first |
| 8 | 0 | 2.4234545 | 14.58 | 0 | 0 | decenter first |
| 10 | 0 | 1.2664785 | -20.23 | 0 | 0 | decenter first |
| 12 | 0 | 3.850415 | -44.81 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.45 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.032 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.31 mm was traced with a ray close to
  the axial ray (in y it is 23.43 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
