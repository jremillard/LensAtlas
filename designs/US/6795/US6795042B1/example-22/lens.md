# Eyepiece for a head-worn display with freeform prisms, 20.37 mm

- lens: US6795042B1/example-22
- source: US6795042B1
- example: Example 22, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 20.37
- half_field_deg: 14.9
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.1), (0, -9.1), (12, 0), (12, 9.1), (12,
  -9.1).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 4.43 | 1.4924 / 107 | surface 2 in the patent |
| 3 | even asphere | -31.17 | 1.51 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -104.32 | 8.054195 | 1.5254 / 56.2 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -12.8349334 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -104.32 | 5.2391104 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0.592052 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -24.4607308 | 1.5254 / 56.2 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 14.2099626 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -19.7618323 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 2.11 | air | surface 11 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -2.339200E-06 | 1.441700E-08 |
| 5 | 0 | -1.116000E-05 | 1.386600E-08 |
| 9 | 0 | -1.116000E-05 | 1.386600E-08 |

| term | surface 7 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.011076 | -0.026908 | -0.047273 | 0.013337 | -0.0074443 | 0.0081792 |
| x^0 y^2 | -0.0097026 | -0.02203 | -0.029318 | 0.0077917 | -0.011004 | 0.0074722 |
| x^2 y^1 | 1.245300E-04 | 0.0030544 | 4.853300E-04 | 5.290300E-06 | -3.443500E-04 |  |
| x^0 y^3 | 8.633100E-05 | -0.0020443 | -0.0021511 | 3.223600E-05 | -2.741600E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 10.49 | -6.19 | 0 | 0 | decenter first |
| 6 | 0 | -11.5256472 | 30.95 | 0 | 0 | decenter first |
| 8 | 0 | 5.7423936 | -30.95 | 0 | 0 | decenter first |
| 10 | 0 | 7.4988081 | -49.16 | 0 | 0 | decenter first |
| 12 | 0 | 0.0931369 | 166.81 | 0 | 0 | decenter first |
| 14 | 0 | 1.1615279 | 30.55 | 0 | 0 | decenter first |
| 16 | 0 | -7.5072141 | 40.94 | 0 | 0 | decenter first |
| 18 | 0 | 5.550323 | 177.05 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (12, 0) | 4.45 | mm | 0.35 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 9.1) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.006 to
  0.048 mm (rms diameter).
- Focal length: the patent prints none for this example. 20.37 mm was traced with a ray close to
  the axial ray (in y it is 17.56 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
