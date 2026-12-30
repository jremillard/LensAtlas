# Zoom viewfinder with a freeform prism, 0.4 to 0.96 times

- lens: US6643062B1/example-2
- source: US6643062B1
- example: Example 2, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, ideal lens, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- half_field_deg: 25.0
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom viewfinder for a compact camera. Two lenses move and set the magnification. A plastic prism
with free curved faces behind them (two mirror faces inside) folds the light and sets the picture
upright. The picture stands in a field mask behind the prism and is seen through an eyepiece, for
which the patent gives only an ideal lens. By Olympus, from the patent "Finder optical system and
image pickup apparatus using the same".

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
- Stop: surface 17, the pupil of the eye, diameter 4 in all positions.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|
| 1 | 7.83905 | 0.8 | 25.0 | 14.19 | 21.36 |
| 2 | 3.8289 | 3.26703 | 16.7 | 9.27 | 14.16 |
| 3 | 1.2 | 7.43905 | 11.0 | 6.01 | 9.26 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -11.14 | 1.24 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | sphere | 11.67 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 5.86 | 3 | 1.4924 / 57.6 | surface 3 in the patent |
| 4 | even asphere | -7.81 | d4 | air | surface 4 in the patent |
| 5 | sphere | infinity | 1.42 | air | surface 5 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.9204407 | 1.5254 / 56.2 | surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -4.5027863 | mirror | mirror inside the prism, surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 4.2067718 | mirror | mirror inside the prism, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 1.1067653 | air | surface 9 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 20.78 | air | field mask, the picture in between, surface 10 in the patent |
| 16 | ideal lens | infinity | 47.78 | air | focal length 21, stands for the eyepiece, surface 11 in the patent |
| 17 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.499100E-04 | -1.041100E-05 | 1.315900E-06 |
| 4 | 0 | 6.065600E-04 | 4.882400E-06 | 1.302300E-06 |

| term | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0023369 | 0.0089068 | 0.0023369 | -0.0095974 |
| x^0 y^2 | -1.352800E-04 | 0.0067547 | -1.352800E-04 | -0.015589 |
| x^2 y^1 | 2.134900E-04 | 9.619700E-04 | 2.134900E-04 | -0.0011372 |
| x^0 y^3 | -4.140600E-05 | 1.715400E-04 | -4.140600E-05 | -6.856900E-04 |
| x^4 y^0 | 0.001004 | 9.937400E-04 | 0.001004 | 1.576700E-04 |
| x^2 y^2 | 4.854200E-05 | 2.368400E-04 | 4.854200E-05 | 2.976600E-04 |
| x^0 y^4 | 4.014900E-05 | 2.410200E-04 | 4.014900E-05 | 2.734000E-04 |
| x^4 y^1 | 4.413600E-05 | -7.161800E-05 | 4.413600E-05 | 5.987500E-04 |
| x^2 y^3 | 2.752700E-05 | 8.410800E-05 | 2.752700E-05 | 9.011600E-05 |
| x^0 y^5 | 3.835500E-06 | 5.726100E-06 | 3.835500E-06 | 1.092100E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.11 | -0.83 | 0 | 0 | decenter first |
| 8 | 0 | -4.1327383 | 27.6 | 0 | 0 | decenter first |
| 10 | 0 | 2.3094189 | -27.6 | 0 | 0 | decenter first |
| 12 | 0 | 5.9596872 | -54.91 | 0 | 0 | decenter first |
| 14 | 0 | -0.0084059 | 0.16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (14.19, 0) | 0.4 |  | 0.042 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 21.36) and (0, -21.36) | 0.4 |  | 0.058 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (6.01, 0) | 0.96 |  | 0.054 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 9.26) and (0, -9.26) | 0.96 |  | 0.038 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent gives only the distance of the eyepiece (OCL) from the field mask and from the eye.
  The text says that its focal length is 21.0 mm, and so an ideal lens with this focal length
  stands in its place.
- Fields: the text prints 14.19° and 21.36° for the wide end. For the other two positions they
  were calculated for the same field at the eye, with the printed magnification 0.96 at the long
  end and about 0.62 (the square root of the product) in the middle.
- Traced magnification in x and y: 0.370 and 0.359; 0.582 and 0.583; 0.921 and 0.933. The light of
  each point leaves within 0.03 to 0.09 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
