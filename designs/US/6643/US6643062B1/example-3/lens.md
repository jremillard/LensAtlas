# Zoom viewfinder with a freeform prism, 0.4 to 0.96 times

- lens: US6643062B1/example-3
- source: US6643062B1
- example: Example 3, in text.md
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
| 1 | 8.15555 | 1.1 | 25.0 | 14.19 | 21.36 |
| 2 | 4.39096 | 3.38907 | 16.7 | 9.27 | 14.16 |
| 3 | 2 | 7.25555 | 11.0 | 6.01 | 9.26 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -14.29 | 1.2 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | sphere | 7.24 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 5.64 | 2.67 | 1.4924 / 57.6 | surface 3 in the patent |
| 4 | even asphere | -6.83 | d4 | air | surface 4 in the patent |
| 5 | sphere | infinity | 1.57 | air | surface 5 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.4099982 | 1.5254 / 56.2 | surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -6.2843379 | mirror | mirror inside the prism, surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -4.3540135 | mirror | mirror inside the prism, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -0.1699996 | air | surface 9 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 20.78 | air | field mask, the picture in between, surface 10 in the patent |
| 16 | ideal lens | infinity | 29.86 | air | focal length 21, stands for the eyepiece, surface 11 in the patent |
| 17 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.049800E-04 | -7.545900E-05 | 5.269100E-06 |
| 4 | 0 | 0.0010789 | -7.561000E-05 | 6.372200E-06 |

| term | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.057553 | -0.0017485 | -8.937200E-04 | 0.034173 |
| x^0 y^2 | -0.081248 | -0.0047051 | 0.0015599 | 0.038829 |
| x^2 y^1 | -4.773000E-04 | -1.511200E-04 | -1.153400E-04 | -7.278300E-04 |
| x^0 y^3 | 0.0019712 | 1.784100E-05 | -1.621800E-04 | -2.552500E-04 |
| x^4 y^0 | -6.921900E-04 | 2.228900E-04 | -3.385700E-05 | 9.234000E-05 |
| x^2 y^2 | -7.148200E-04 | 2.359700E-04 | -3.888800E-05 | 2.318400E-04 |
| x^0 y^4 | -4.913200E-04 | 3.672700E-05 | 3.420900E-06 | 1.469700E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 0.01 | 0 | 0 | decenter first |
| 8 | 0 | 0.0105952 | 49 | 0 | 0 | decenter first |
| 10 | 0 | 7.2362143 | -90.02 | 0 | 0 | decenter first |
| 12 | 0 | 3.7862206 | 40.88 | 0 | 0 | decenter first |
| 14 | 0 | 0.0003857 | -179.87 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (14.19, 0) | 0.4 |  | 0.019 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 21.36) and (0, -21.36) | 0.4 |  | 0.057 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (6.01, 0) | 0.96 |  | 0.012 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 9.26) and (0, -9.26) | 0.96 |  | 0.024 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The Abbe number of the first lens is printed as 80.5 with the index 1.5842. All other examples
  have 30.5 there, and this is used.
- The patent gives only the distance of the eyepiece (OCL) from the field mask and from the eye.
  The text says that its focal length is 21.0 mm, and so an ideal lens with this focal length
  stands in its place.
- Fields: the text prints 14.19° and 21.36° for the wide end. For the other two positions they
  were calculated for the same field at the eye, with the printed magnification 0.96 at the long
  end and about 0.62 (the square root of the product) in the middle.
- Traced magnification in x and y: 0.386 and 0.359; 0.610 and 0.586; 0.968 and 0.943. The light of
  each point leaves within 0.03 to 0.13 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
