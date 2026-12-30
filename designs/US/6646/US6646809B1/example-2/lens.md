# Eyepiece for a head-worn display with a prism and two reflections, 17.81 mm

- lens: US6646809B1/example-2
- source: US6646809B1
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 17.78
- half_field_deg: 18.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free-form faces, a glass prism
that brings the light of the lamp to the display, and the cover glass of the display. The table
runs backwards, from the eye to the display. By Canon, from the patent "Image display apparatus,
image display system, and image display element".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and a tilt angle, from the middle of the
  pupil. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.2), (0, -11.2), (15, 0), (15, 11.2), (15,
  -11.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.4403187 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -460.248 | 4.4415129 | 1.571 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -51.494 | 20.9606094 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -460.248 | 9.1249015 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -212.022 | -0.0052047 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -1.7846562 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 3.2092774 | 1.5163 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.1 | air | surface 8 in the patent |
| 16 | sphere | infinity | 1.1 | 1.523 | surface 9 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 | -6.789403E-07 | 1.329591E-05 | -6.789403E-07 | 0.00123119 |
| x^2 y^0 | -0.00157258 | -0.00587602 | -0.00157258 | 0.0101551 |
| x^0 y^2 | 2.881993E-04 | -0.00267636 | 2.881993E-04 | -0.0285965 |
| x^2 y^1 | -2.086319E-05 | -4.439814E-05 | -2.086319E-05 | -0.0041578 |
| x^0 y^3 | 8.312745E-06 | -1.167214E-05 | 8.312745E-06 | -0.00107441 |
| x^4 y^0 | 6.586215E-08 | -3.308767E-06 | 6.586215E-08 | 7.281800E-05 |
| x^2 y^2 | -5.598943E-07 | -3.935170E-06 | -5.598943E-07 | 6.579000E-04 |
| x^0 y^4 | 9.421128E-08 | -1.953908E-07 | 9.421128E-08 | 1.150820E-04 |
| x^4 y^1 | 3.447755E-09 | -1.215800E-07 | 3.447755E-09 | 9.735000E-06 |
| x^2 y^3 | -8.926430E-09 | -1.530400E-07 | -8.926430E-09 | -1.714600E-05 |
| x^0 y^5 | 3.474150E-10 | -1.375560E-07 | 3.474150E-10 | -1.777000E-06 |
| x^6 y^0 | -1.166700E-11 | -3.261300E-09 | -1.166700E-11 |  |
| x^4 y^2 | 5.324100E-11 | -4.518900E-09 | 5.324100E-11 |  |
| x^2 y^4 | -5.666100E-11 | -6.501900E-09 | -5.666100E-11 |  |
| x^0 y^6 | -2.764900E-11 | 2.810100E-09 | -2.764900E-11 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -66.110039 | 6.97 | 0 | 0 | decenter first |
| 4 | 0 | 64.8774109 | 22.72 | 0 | 0 | decenter first |
| 6 | 0 | -61.5585765 | -22.72 | 0 | 0 | decenter first |
| 8 | 0 | 78.1680052 | -47.91 | 0 | 0 | decenter first |
| 10 | 0 | 8.6979825 | -7.19 | 0 | 0 | decenter first |
| 12 | 0 | -0.0015521 | -16.26 | 0 | 0 | decenter first |
| 14 | 0 | -0.9346329 | 30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent gives the faces of the prism as a sphere plus Zernike terms (C5, C6, C10 and so on).
  They were multiplied out to powers of x and y; a constant part of the sum was put into the place
  of the face.
- The patent prints no Abbe numbers.
- Focal length as the patent defines it: height on the display divided by the tangent of the field
  angle, in y the mean of the upper and lower edge. That gives 17.80 mm in x and 19.03 mm in y;
  the patent prints 17.78 and 19.01 mm.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.020 to
  0.050 mm (rms diameter).
- Focal length: the patent prints none for this example. 17.81 mm was traced with a ray close to
  the axial ray (in y it is 18.28 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
