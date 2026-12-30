# Zoom viewfinder with prisms, 56 to 16 degrees high, image erected by reflections

- lens: US6775073B2/example-2
- source: US6775073B2
- example: Example 2, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- half_field_deg: 32.3
- wavelength_um: 0.58756
- reading: AI

## Description

A real-image viewfinder for a camera, by Olympus: four lenses in three groups, two prisms and a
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
- Stop: surface 32, the pupil of the eye, diameter 4 in all positions.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | d6 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 13.2575 | 1.3095 | 6.133 | 32.3 | 19.14 | 27.81 |
| 2 | 8.8828 | 7.7569 | 4.0603 | 18.4 | 10.37 | 15.55 |
| 3 | 4.7153 | 15.0162 | 0.9685 | 9.3 | 5.12 | 7.75 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 515.7701 | 1 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | even asphere | 10.4365 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 10.5246 | 4.31 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | even asphere | -17.6999 | d4 | air | surface 4 in the patent |
| 5 | even asphere | -9.74 | 1 | 1.5842 / 30.3 | surface 5 in the patent |
| 6 | even asphere | 7.783 | d6 | air | surface 6 in the patent |
| 7 | sphere | 8.2037 | 6 | 1.5254 / 55.8 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -4.7269967 | mirror | mirror inside the prism, surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | -1273.0059 | 0.499866 | air | surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | even asphere | 11.0643 | 6.9998223 | 1.5254 / 55.8 | surface 10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | -6.1752073 | mirror | mirror inside the prism, surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 8.4975974 | mirror | mirror inside the prism, surface 12 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -0.0005065 | air | surface 13 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 2.23 | air | surface 14 in the patent |
| 22 | sphere | infinity | 4.449 | air | surface 15 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 10.6722597 | 1.5254 / 55.8 | surface 16 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -5.9921284 | mirror | mirror inside the prism, surface 17 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 8.0264918 | mirror | mirror inside the prism, surface 18 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 20.8364406 | air | surface 19 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.451 | -6.354100E-05 | 1.356000E-06 | -5.305200E-09 |
| 3 | -0.30917 | -1.712900E-04 | 1.353800E-06 | -1.298000E-08 |
| 4 | 0.51325 | 7.686100E-05 | 7.994900E-07 | -9.158500E-09 |
| 5 | 0.75379 | 4.715400E-04 | -4.370500E-05 | 2.696900E-06 |
| 6 | -1.6947 | -3.719400E-04 | 2.398200E-05 | -1.873700E-06 |
| 11 | 0 | 0.0013485 | 3.224700E-06 | -2.145600E-07 |
| 13 | 0.22528 | 9.163000E-04 | -1.823700E-05 | 8.904600E-08 |

| term | surface 24 | surface 26 | surface 28 | surface 30 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0077967 | 0.0045073 | 0.012566 | 0.0045073 |
| x^0 y^2 | 0.011298 | 0.0016534 | 0.010594 | 0.0016534 |
| x^2 y^1 | 0.0028069 | 3.648500E-05 | 7.311800E-05 | 3.648500E-05 |
| x^0 y^3 | -0.0019209 | -7.697500E-05 | -2.610900E-05 | -7.697500E-05 |
| x^4 y^0 | -2.347000E-04 | 3.220000E-06 | 4.254500E-06 | 3.220000E-06 |
| x^2 y^2 | -4.369500E-04 | -2.369300E-05 | -7.441500E-06 | -2.369300E-05 |
| x^0 y^4 | 9.411200E-05 | 4.022800E-06 | 9.440200E-07 | 4.022800E-06 |
| x^4 y^1 | -5.569100E-05 |  | 5.420500E-07 |  |
| x^2 y^3 | 5.065800E-06 |  | -1.627600E-06 |  |
| x^0 y^5 |  |  | 4.131900E-07 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 38 | 0 | 0 | decenter first |
| 10 | 0 | 3.6950895 | -142 | 0 | 0 | decenter first |
| 12 | 0 | 0.0000737 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0004229 | 48.5 | 0 | 0 | decenter first |
| 16 | 0 | 6.9811203 | 24.25 | 0 | 0 | decenter first |
| 18 | 0 | -3.8288464 | -24.25 | 0 | 0 | decenter first |
| 20 | 0 | 6.9815924 | 0 | 0 | 0 | decenter first |
| 23 | 0 | -2.433 | -26.104 | 0 | 0 | decenter first |
| 25 | 0 | 0.3264887 | 65.975 | 0 | 0 | decenter first |
| 27 | 0 | 5.7169217 | 29.389 | 0 | 0 | decenter first |
| 29 | 0 | -2.0406438 | -29.389 | 0 | 0 | decenter first |
| 31 | 0 | -1.3115033 | 15.569 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (19.14, 0) | 0.49 |  | 0.026 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 27.81) and (0, -27.81) | 0.49 |  | 0.021 | printed | text, data of the example |
| m_x2 | magnification, tangent of the angle behind divided by the tangent in front | position 2, field (10.37, 0) | 0.93 |  | 0.026 | printed | text, data of the example |
| m_y2 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 2, fields (0, 15.55) and (0, -15.55) | 0.93 |  | 0.057 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (5.12, 0) | 1.9 |  | 0.024 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 7.75) and (0, -7.75) | 1.9 |  | 0.16 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Behind the eye the patent puts an ideal lens and an image plane for its own calculation. They
  are left out here.
- Traced magnification in x and y: 0.472 and 0.475; 0.912 and 0.971; 1.883 and 2.011. The light of
  each point leaves within 0.08 to 0.73 degrees (rms in one direction).
- With the full pupil up to 11 of 30 rays of a point at the edge of the field miss a surface, so
  the edge gets less light, or a number of the table is a little wrong.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
