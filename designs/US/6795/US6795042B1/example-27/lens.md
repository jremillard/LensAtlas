# Eyepiece for a head-worn display with freeform prisms, 26.93 mm

- lens: US6795042B1/example-27
- source: US6795042B1
- example: Example 27, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 26.93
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
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.12 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -109.37 | 6.916011 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.7649704 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -109.37 | 6.916011 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -7.8474522 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -0.9358637 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -15.9953558 | 1.5254 / 56.2 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 14.2660869 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 6.23 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.742200E-05 | -4.186900E-08 |
| 7 | 0 | 2.742200E-05 | -4.186900E-08 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 |  |  |  | -0.0033381 |  |  |
| x^2 y^0 | -0.011126 | -0.011126 | 0.036878 | -0.10254 | 0.023287 | -0.01998 |
| x^0 y^2 | -0.010227 | -0.010227 | 0.035702 | -0.025575 | 0.018127 | -0.019644 |
| x^2 y^1 | -6.058800E-05 | -6.058800E-05 | -0.020106 | -0.020239 | -4.070300E-04 |  |
| x^0 y^3 | -3.031800E-05 | -3.031800E-05 | -0.0098201 | -0.0058721 | -2.467600E-04 |  |
| x^4 y^0 | 7.905500E-06 | 7.905500E-06 | 0.002101 | 0.0010962 | 1.947000E-05 | 1.891300E-04 |
| x^2 y^2 | 1.110500E-05 | 1.110500E-05 | -0.0019983 |  | 3.117800E-05 | 4.009500E-04 |
| x^0 y^4 | 1.060400E-06 | 1.060400E-06 | 9.882700E-04 | 4.781500E-04 | -3.092900E-07 | 5.152400E-04 |
| x^4 y^1 | 2.859700E-07 | 2.859700E-07 |  |  |  |  |
| x^2 y^3 | 1.549800E-07 | 1.549800E-07 |  |  |  |  |
| x^0 y^5 | 1.428300E-07 | 1.428300E-07 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.56 | 2.57 | 0 | 0 | decenter first |
| 4 | 0 | -6.4463705 | 20.97 | 0 | 0 | decenter first |
| 6 | 0 | 3.5443184 | -20.97 | 0 | 0 | decenter first |
| 8 | 0 | -6.4463705 | 20.97 | 0 | 0 | decenter first |
| 10 | 0 | 19.465721 | 48.45 | 0 | 0 | decenter first |
| 12 | 0 | -0.4528346 | 12.74 | 0 | 0 | decenter first |
| 14 | 0 | -7.1611097 | -49.04 | 0 | 0 | decenter first |
| 16 | 0 | 4.3251549 | -35.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.45 | mm | 0.33 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.006 to
  0.360 mm (rms diameter).
- Focal length: the patent prints none for this example. 26.93 mm was traced with a ray close to
  the axial ray (in y it is 28.02 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
