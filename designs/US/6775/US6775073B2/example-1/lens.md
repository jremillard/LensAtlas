# Zoom viewfinder with prisms, 40 to 11 degrees high, image erected by reflections

- lens: US6775073B2/example-1
- source: US6775073B2
- example: Example 1, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- half_field_deg: 23.5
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

| position | d2 | d5 | d7 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 5.4464 | 0.3987 | 4.5429 | 23.5 | 13.74 | 19.82 |
| 2 | 1.5052 | 5.7848 | 3.098 | 10.2 | 5.79 | 8.51 |
| 3 | 0.7681 | 8.5745 | 1.0454 | 6.5 | 3.66 | 5.39 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -34.1181 | 0.7 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | even asphere | 5.5315 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 4.8556 | 3.15 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | even asphere | -8.072 | 0.7 | air | surface 4 in the patent |
| 5 | sphere | infinity | d5 | air | surface 5 in the patent |
| 6 | even asphere | -2.6654 | 0.7 | 1.5842 / 30.5 | surface 6 in the patent |
| 7 | even asphere | -85.9352 | d7 | air | surface 7 in the patent |
| 8 | even asphere | 4.2881 | 3.15 | 1.5254 / 55.8 | surface 8 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -2.4819257 | mirror | mirror inside the prism, surface 9 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | -2.4584 | 0.7006859 | air | surface 10 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | even asphere | -2.3646 | 3.4607521 | 1.5254 / 55.8 | surface 11 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | -2.1658681 | mirror | mirror inside the prism, surface 12 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 3.6563489 | mirror | mirror inside the prism, surface 13 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.6873078 | air | surface 14 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 4.955 | air | surface 15 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 10.1864908 | 1.5254 / 55.8 | surface 16 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -5.1078993 | mirror | mirror inside the prism, surface 17 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 5.6807787 | mirror | mirror inside the prism, surface 18 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | 21.301586 | air | surface 19 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.0012442 | -1.011100E-05 | -6.294200E-07 | 1.754500E-08 |
| 3 | -4.1046 | 0.0033305 | -2.605700E-04 | 1.264400E-05 | -2.797300E-07 |
| 4 | 0 | 0.0014412 | -1.212700E-04 | 8.063900E-06 | -2.171500E-07 |
| 6 | 0 | 0.044688 | -0.0098426 | 0.0016876 | -9.862800E-05 |
| 7 | 0 | 0.028361 | -0.0059309 | 5.647900E-04 | 0 |
| 8 | 0 | -0.0016714 | 5.160500E-04 | -5.361900E-05 | 0 |
| 12 | -2.7145 | 0.011865 | 6.614000E-04 | 0 | 0 |
| 14 | -0.3112 | 0.047317 | -0.0036651 | 3.187200E-04 | 0 |

| term | surface 24 | surface 26 | surface 28 | surface 30 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 2.088100E-04 | 0.012971 | 0.019439 | 0.012971 |
| x^0 y^2 | 0.05401 | 0.0017271 | 0.013742 | 0.0017271 |
| x^2 y^1 | -0.0022942 | 2.359900E-04 | 1.536800E-04 | 2.359900E-04 |
| x^0 y^3 | -0.0021754 | -1.255900E-05 | -1.029500E-04 | -1.255900E-05 |
| x^4 y^0 | 1.051700E-05 | 6.068200E-05 | 1.563700E-05 | 6.068200E-05 |
| x^2 y^2 | -1.127700E-04 | 6.387900E-05 | 2.865400E-05 | 6.387900E-05 |
| x^0 y^4 | -1.532100E-04 | 3.133500E-05 | 6.770000E-06 | 3.133500E-05 |
| x^4 y^1 | 5.609400E-04 |  | -8.309500E-07 |  |
| x^2 y^3 | 3.320200E-05 |  | 1.143200E-06 |  |
| x^0 y^5 |  |  | 1.181800E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 9 | 0 | 0 | 38 | 0 | 0 | decenter first |
| 11 | 0 | 1.9390268 | -142 | 0 | 0 | decenter first |
| 13 | 0 | -0.0005269 | 0 | 0 | 0 | decenter first |
| 15 | 0 | -0.0167286 | 59 | 0 | 0 | decenter first |
| 17 | 0 | 3.5970522 | 29.5 | 0 | 0 | decenter first |
| 19 | 0 | -2.0641904 | -29.5 | 0 | 0 | decenter first |
| 21 | 0 | 3.5963451 | 0 | 0 | 0 | decenter first |
| 23 | 0 | -3.306 | -36.984 | 0 | 0 | decenter first |
| 25 | 0 | 1.6423173 | 80.932 | 0 | 0 | decenter first |
| 27 | 0 | 2.4863415 | 25.594 | 0 | 0 | decenter first |
| 29 | 0 | -0.035808 | -25.594 | 0 | 0 | decenter first |
| 31 | 0 | 1.7298113 | -0.354 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (13.74, 0) | 0.41 |  | 0.016 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 19.82) and (0, -19.82) | 0.41 |  | 0.041 | printed | text, data of the example |
| m_x2 | magnification, tangent of the angle behind divided by the tangent in front | position 2, field (5.79, 0) | 0.99 |  | 0.0099 | printed | text, data of the example |
| m_y2 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 2, fields (0, 8.51) and (0, -8.51) | 0.99 |  | 0.024 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (3.66, 0) | 1.56 |  | 0.016 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 5.39) and (0, -5.39) | 1.56 |  | 0.042 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Behind the eye the patent puts an ideal lens and an image plane for its own calculation. They
  are left out here.
- Traced magnification in x and y: 0.399 and 0.381; 0.996 and 0.973; 1.561 and 1.530. The light of
  each point leaves within 0.03 to 2.00 degrees (rms in one direction).
- With the full pupil up to 15 of 30 rays of a point at the edge of the field miss a surface, so
  the edge gets less light, or a number of the table is a little wrong.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
