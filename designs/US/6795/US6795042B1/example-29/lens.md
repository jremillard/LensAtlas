# Eyepiece for a head-worn display with freeform prisms, 36 mm

- lens: US6795042B1/example-29
- source: US6795042B1
- example: Example 29, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 36
- half_field_deg: 8.7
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.26), (0, -5.26), (7, 0), (7, 5.26), (7,
  -5.26).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.4 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 1285.39 | 5.148559 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.0341222 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | 1285.39 | 8.9647803 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.2074632 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -13.866339 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 8.819346 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 1.73 | air | surface 8 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 6.459900E-07 | -3.786100E-10 |
| 7 | 0 | 6.459900E-07 | -3.786100E-10 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0036795 | -3.148900E-04 | -0.0022969 | 0.0022969 | 0.025793 |
| x^0 y^2 | -0.0021319 | 0.0052538 | -4.776700E-04 | 4.776700E-04 | -0.0042457 |
| x^2 y^1 | -5.840500E-05 | 0.0012817 | 3.156900E-04 | -3.156900E-04 |  |
| x^0 y^3 | -6.566400E-05 | 0.0012156 | 1.993900E-04 | -1.993900E-04 |  |
| x^4 y^0 | 8.243100E-07 | 5.132700E-06 | 4.196900E-07 | -4.196900E-07 | -4.874500E-04 |
| x^2 y^2 | 1.460300E-06 | -1.036200E-05 | 1.366000E-05 | -1.366000E-05 | -1.744300E-04 |
| x^0 y^4 | 1.457100E-06 | 4.761800E-05 | 4.681700E-06 | -4.681700E-06 | -3.671700E-05 |
| x^4 y^1 | -5.637400E-08 |  |  |  |  |
| x^2 y^3 | -3.729200E-08 |  |  |  |  |
| x^0 y^5 | -4.373000E-08 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 10.19 | -7.35 | 0 | 0 | decenter first |
| 4 | 0 | -14.2557932 | 32.7 | 0 | 0 | decenter first |
| 6 | 0 | 9.2149445 | -32.7 | 0 | 0 | decenter first |
| 8 | 0 | 13.7662491 | -75.14 | 0 | 0 | decenter first |
| 10 | 0 | -11.5310985 | -168.8 | 0 | 0 | decenter first |
| 12 | 0 | -4.6961944 | -37.42 | 0 | 0 | decenter first |
| 14 | 0 | 3.2211701 | -71.29 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (7, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 5.26) | 3.355 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.024 mm (rms diameter).
- Focal length: the patent prints 36 mm. It is the picture height divided by the tangent of the
  field angle, which the rows height_x and height_y test. Traced with rays close to the axial ray it
  is 38.4 mm in x and 29.4 mm in y.
- A face that is used more than once has a row for each pass.
- The patent does not say from where it counts the places 4 to 7 of the second prism. They only
  fit from a plane halfway between the eyes: 32 mm to the side of the eye and 30 mm in front of
  it, turned by 90 degrees; the display (place 7) counts from the last face of the prism. With
  this the middle ray meets the middle of the display within 0.01 mm in Example 29 and in Example
  30.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
