# Eyepiece for a head-worn display with a freeform prism, 24.96 mm

- lens: US6396639B1/example-4
- source: US6396639B1
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24.96
- half_field_deg: 13.7
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a reflecting display worn on the head. One plastic prism with free curved faces
folds the light and works as the magnifier. The lamp side of the patent is left out here. The
table runs backwards, from the eye to the display. By Olympus, from the patent "Viewing optical
system and image display apparatus using the same".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.3), (0, -8.3), (11, 0), (11, 8.3), (11,
  -8.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.92 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -120.91 | 8.8646016 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.2237567 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -120.91 | 6.3736058 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.8861126 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 118.41 | 4.3656484 | 1.5163 / 64.1 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 2.9677741 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 15.416 | -1.808800E-06 | -1.086800E-08 |
| 7 | 15.416 | -1.808800E-06 | -1.086800E-08 |

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0095691 | 0.0013701 |
| x^0 y^2 | -0.0096261 | -0.0010273 |
| x^2 y^1 | -2.083400E-05 | -1.698900E-04 |
| x^0 y^3 | -1.026800E-05 | -0.002141 |
| x^4 y^0 | -1.477900E-06 | -1.011300E-04 |
| x^2 y^2 | -5.913300E-06 | -2.284200E-05 |
| x^0 y^4 | -2.327700E-06 | -2.507100E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.16 | -4.31 | 0 | 0 | decenter first |
| 4 | 0 | -0.0062169 | 21.96 | 0 | 0 | decenter first |
| 6 | 0 | -3.3092335 | -21.96 | 0 | 0 | decenter first |
| 8 | 0 | 15.7756188 | -34.84 | 0 | 0 | decenter first |
| 10 | 0 | -0.1153451 | -11.29 | 0 | 0 | decenter first |
| 12 | 0 | 1.0900982 | -30.21 | 0 | 0 | decenter first |
| 14 | 0 | -2.3287802 | 28.71 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (11, 0) | 4.8 | mm | 0.24 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 8.3) | 3.6 | mm | 0.29 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.051 mm (rms diameter).
- Focal length: the patent prints none for this example. 24.96 mm was traced with a ray close to
  the axial ray (in y it is 26.32 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
