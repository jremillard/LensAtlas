# Zoom viewfinder with prisms, 44 to 19 degrees high, image erected by reflections

- lens: US6775073B2/example-3
- source: US6775073B2
- example: Example 3, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- half_field_deg: 24.7
- wavelength_um: 0.58756
- reading: AI

## Description

A real-image viewfinder for a camera, by Olympus: three lenses in three groups, a prism and a
free-form eyepiece prism. The front lenses form a small upside-down image in the middle; the
reflections in the prisms turn it upright, and the last prism, with three free-form faces, is the
eyepiece. Two faces of it are used twice or as mirrors. Zooming moves the front lenses. The object
is 3 m away and the light leaves nearly parallel.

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

- Object at a distance of 3000 from surface 1.
- Stop: surface 28, the pupil of the eye, diameter 4 in all positions.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | d6 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 4.3515 | 2.0355 | 0.7 | 24.7 | 12.4 | 21.98 |
| 2 | 1.7646 | 2.7203 | 2.6021 | 17.5 | 8.78 | 15.38 |
| 3 | 0.7863 | 0.5383 | 5.7624 | 10.8 | 5.38 | 9.38 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -10.5156 | 0.7 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | even asphere | 5.3473 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 7.0736 | 1.4 | 1.4924 / 57.6 | surface 3 in the patent |
| 4 | sphere | 34.3296 | d4 | air | surface 4 in the patent |
| 5 | even asphere | 6.0466 | 2.1 | 1.4924 / 57.6 | surface 5 in the patent |
| 6 | even asphere | -6.5028 | d6 | air | surface 6 in the patent |
| 7 | even asphere | -14.5037 | 2.8 | 1.5254 / 55.8 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -4.1655935 | mirror | mirror inside the prism, surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -2.0166685 | mirror | mirror inside the prism, surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 3.4077573 | mirror | mirror inside the prism, surface 10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 1.05 | air | surface 12 in the patent |
| 18 | sphere | infinity | 4.546 | air | surface 13 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 6.4383166 | 1.5254 / 55.8 | surface 14 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | -5.4971515 | mirror | mirror inside the prism, surface 15 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 6.787154 | mirror | mirror inside the prism, surface 16 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 25.0969076 | air | surface 17 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -33.934 | 0.018172 | -0.0038649 | 4.598500E-04 | -2.182100E-05 |
| 3 | 0.88664 | -0.0020726 | 4.115500E-04 | -6.291400E-05 | 3.284100E-06 |
| 5 | -0.17068 | -6.130100E-05 | -3.362400E-05 | -4.499300E-06 | 1.231500E-07 |
| 6 | -0.39392 | 0.0026168 | -3.586300E-04 | 3.542800E-05 | -1.614100E-06 |
| 7 | 7.6696 | -6.986200E-04 | 2.094200E-04 | -3.557300E-05 | 0 |

| term | surface 20 | surface 22 | surface 24 | surface 26 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.011671 | 0.014879 | 0.020009 | 0.014879 |
| x^0 y^2 | 0.052231 | 0.0061261 | 0.015352 | 0.0061261 |
| x^2 y^1 | -7.137100E-04 | -0.0013205 | -2.920400E-04 | -0.0013205 |
| x^0 y^3 | 7.682400E-04 | -6.752300E-04 | -1.343100E-04 | -6.752300E-04 |
| x^4 y^0 | 7.403700E-04 | 1.779200E-05 | 7.846200E-06 | 1.779200E-05 |
| x^2 y^2 | 0.0011806 | 3.604700E-05 | 2.642000E-06 | 3.604700E-05 |
| x^0 y^4 | -6.296600E-04 | 2.400700E-05 | -8.425800E-06 | 2.400700E-05 |
| x^4 y^1 | 2.858400E-04 |  | -2.420000E-08 |  |
| x^2 y^3 | -1.940300E-04 |  | -6.581400E-07 |  |
| x^0 y^5 | 1.693800E-05 |  | 1.110500E-07 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 38 | 0 | 0 | decenter first |
| 10 | 0 | 3.2542761 | -83 | 0 | 0 | decenter first |
| 12 | 0 | 3.3559288 | 29.5 | 0 | 0 | decenter first |
| 14 | 0 | -1.9277966 | -29.5 | 0 | 0 | decenter first |
| 16 | 0 | 3.3205734 | 0 | 0 | 0 | decenter first |
| 19 | 0 | -3.427 | -36.301 | 0 | 0 | decenter first |
| 21 | 0 | 0.8863696 | 81.917 | 0 | 0 | decenter first |
| 23 | 0 | 4.3867339 | 23.398 | 0 | 0 | decenter first |
| 25 | 0 | -1.8430001 | -23.398 | 0 | 0 | decenter first |
| 27 | 0 | 5.897314 | -0.616 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (12.4, 0) | 0.43 |  | 0.0043 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 21.98) and (0, -21.98) | 0.43 |  | 0.025 | printed | text, data of the example |
| m_x2 | magnification, tangent of the angle behind divided by the tangent in front | position 2, field (8.78, 0) | 0.61 |  | 0.0061 | printed | text, data of the example |
| m_y2 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 2, fields (0, 15.38) and (0, -15.38) | 0.61 |  | 0.0071 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (5.38, 0) | 0.99 |  | 0.013 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 9.38) and (0, -9.38) | 0.99 |  | 0.023 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Behind the eye the patent puts an ideal lens and an image plane for its own calculation. They
  are left out here.
- Traced magnification in x and y: 0.431 and 0.412; 0.611 and 0.605; 0.999 and 1.006. The light of
  each point leaves within 0.10 to 0.78 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
