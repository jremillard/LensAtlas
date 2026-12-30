# Eyepiece for a head-worn display with a freeform prism, 23.75 mm

- lens: US6501602B2/example-4
- source: US6501602B2
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 23.75
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

One plastic prism with free curved faces and one small display for both eyes. The light is thrown
to and fro four times inside. The light path is not in one plane: it turns sideways as well. By
Olympus, from the patent "Image display apparatus having three-dimensionally decentered optical
path".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5), (-10, 0), (-10, 7.5), (-10, -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.98 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -500.17 | 8.6671658 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -14.3603037 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -500.17 | 17.3764456 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 18.4951226 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -23.258875 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 3.08 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 9.308400E-08 | 1.347400E-10 |
| 7 | 0 | 9.308400E-08 | 1.347400E-10 |

| term | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.013536 | 0.014969 | 1.706500E-04 | -0.0048208 |
| x^1 y^1 | 4.624500E-04 | 0.0012737 | 3.108800E-04 |  |
| x^0 y^2 | -0.0069775 | 0.0046242 | -0.014618 | -0.038445 |
| x^3 y^0 | -8.127300E-06 | -1.236100E-05 | 3.377800E-06 |  |
| x^2 y^1 | -4.781400E-05 | -9.273400E-05 | -1.257800E-04 |  |
| x^1 y^2 | 4.644400E-06 | -8.841000E-05 | -3.032900E-05 |  |
| x^0 y^3 | 3.104600E-06 | -1.199700E-04 | -1.324700E-04 |  |
| x^4 y^0 | -7.178000E-07 | 2.336000E-06 | 4.917500E-07 | -1.820200E-04 |
| x^3 y^1 | 3.276500E-07 | -5.409300E-07 | 7.370100E-07 |  |
| x^2 y^2 | -4.348900E-06 | 1.414300E-06 | 1.322400E-05 | 0.0012546 |
| x^1 y^3 | 3.836400E-07 | -2.465300E-07 | 1.845300E-06 |  |
| x^0 y^4 | -9.272700E-07 | -1.386600E-06 | 1.546500E-06 | 0.0013986 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 1.92 | 12.51 | -7.01 | -2.86 | 0 | decenter first |
| 4 | -1.6496005 | -13.3562403 | 30.979191 | -2.2989981 | -1.476742 | decenter first |
| 6 | 0.8939192 | 7.0151754 | -31.0346962 | 1.2099281 | 2.4498888 | decenter first |
| 8 | 3.3011215 | 26.782073 | 140.8782729 | -3.0699639 | -1.8043218 | decenter first |
| 10 | 1.2045031 | -5.9116336 | 31.8366081 | 7.5623476 | -0.4515761 | decenter first |
| 12 | -2.5279263 | 5.8054389 | -165.6118018 | 6.627398 | -1.6958874 | decenter first |
| 14 | 0 | 0 | 0 | 0 | 2.39 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.034 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.358 | mm | 0.17 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table of the surfaces in the patent is that of another example: it lists eight faces and two
  prisms. The text describes one prism with five faces, and there are only five shapes and six
  places (the last one is the image). This was used: the light passes face 2, is reflected at faces
  3, 4, 5 and 6, and leaves through face 7. Faces 2 and 4 are the same one.
- Read by meaning: the text writes C_16 for C_15 in the list of surface 5, and C_6 for C_8
  (-1.2578 x 10^-4) in the list of surface 6.
- Misprint: the patent prints the angle beta of surface 6 (displacement 4) as 6.84. With it the
  light does not reach the display. With -6.84 the picture is sharp and in the middle of the
  display, so this is used. No other single change does this.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.044 mm (rms diameter).
- Focal length: the patent prints none for this example. 23.75 mm was traced with a ray close to
  the axial ray (in y it is 23.10 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
