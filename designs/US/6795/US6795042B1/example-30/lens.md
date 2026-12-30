# Eyepiece for a head-worn display with freeform prisms, 34 mm

- lens: US6795042B1/example-30
- source: US6795042B1
- example: Example 30, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 34
- half_field_deg: 9.3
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.64), (0, -5.64), (7.5, 0), (7.5, 5.64),
  (7.5, -5.64).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30.07 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 368.58 | 8.7212496 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -15.5203361 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | 368.58 | 0.9889421 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 11.9835973 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -12.8321773 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 8.9084728 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 1.82 | air | surface 8 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 7.684100E-07 | -3.675600E-11 |
| 7 | 0 | 7.684100E-07 | -3.675600E-11 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0027696 | 3.360900E-04 | -0.0037622 | 0.0037622 | 0.028169 |
| x^0 y^2 | -0.0014546 | 0.084179 | -0.0036532 | 0.0036532 | 4.538800E-04 |
| x^2 y^1 | -5.760800E-05 | -3.141900E-05 | 1.552600E-04 | -1.552600E-04 |  |
| x^0 y^3 | -9.233400E-05 | 0.0031128 | -5.488700E-06 | 5.488700E-06 |  |
| x^4 y^0 | 5.816300E-07 | 3.403000E-05 | 7.403500E-06 | -7.403500E-06 | -4.584800E-04 |
| x^2 y^2 | 3.507400E-06 | -1.163400E-04 | 1.076300E-05 | -1.076300E-05 | -8.768900E-05 |
| x^0 y^4 | 2.215200E-06 | 3.957000E-05 | -6.628800E-07 | 6.628800E-07 | -8.805300E-06 |
| x^4 y^1 | -1.805400E-07 |  |  |  |  |
| x^2 y^3 | -1.133400E-07 |  |  |  |  |
| x^0 y^5 | -1.078200E-07 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 17.47 | 1.32 | 0 | 0 | decenter first |
| 4 | 0 | -16.883575 | 27.44 | 0 | 0 | decenter first |
| 6 | 0 | 10.9651479 | -27.44 | 0 | 0 | decenter first |
| 8 | 0 | 12.6461375 | -38.13 | 0 | 0 | decenter first |
| 10 | 0 | -14.9134804 | 142.67 | 0 | 0 | decenter first |
| 12 | 0 | -3.6456583 | -31.72 | 0 | 0 | decenter first |
| 14 | 0 | 6.9499937 | -74.14 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (7.5, 0) | 4.47 | mm | 0.23 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 5.64) | 3.355 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.200 mm (rms diameter).
- Focal length: the patent prints 34 mm. It is the picture height divided by the tangent of the
  field angle, which the rows height_x and height_y test. Traced with rays close to the axial ray it
  is 35.5 mm in x and 27.7 mm in y.
- A face that is used more than once has a row for each pass.
- The patent does not say from where it counts the places 4 to 7 of the second prism. They only
  fit from a plane halfway between the eyes: 32 mm to the side of the eye and 30 mm in front of
  it, turned by 90 degrees; the display (place 7) counts from the last face of the prism. With
  this the middle ray meets the middle of the display within 0.01 mm in Example 29 and in Example
  30.
- The patent prints C_11 of free-form surface 4 as +7.4035E-06. All its other terms are those of
  free-form surface 3 with the opposite sign, because the prism is symmetric. So -7.4035E-06 is
  used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
