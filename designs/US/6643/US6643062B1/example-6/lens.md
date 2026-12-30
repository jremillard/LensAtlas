# Zoom viewfinder with a freeform prism, 0.4 to 0.96 times

- lens: US6643062B1/example-6
- source: US6643062B1
- example: Example 6, in text.md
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
with free curved faces behind them (three mirror faces inside, the last one turned sideways) folds
the light and sets the picture upright. The picture stands in a field mask behind the prism and is
seen through an eyepiece, for which the patent gives only an ideal lens. By Olympus, from the
patent "Finder optical system and image pickup apparatus using the same".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 19, the pupil of the eye, diameter 4 in all positions.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|
| 1 | 7.61614 | 0.42524 | 25.0 | 14.19 | 21.36 |
| 2 | 3.6977 | 2.83762 | 16.7 | 9.27 | 14.16 |
| 3 | 1.2 | 6.84138 | 11.0 | 6.01 | 9.26 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -13.14 | 1.2 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | sphere | 9.36 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 5.82 | 3 | 1.4924 / 57.6 | surface 3 in the patent |
| 4 | even asphere | -7.2 | d4 | air | surface 4 in the patent |
| 5 | sphere | infinity | 1.06 | air | surface 5 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.6499982 | 1.5254 / 56.2 | surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -4.8083261 | mirror | mirror inside the prism, surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -4.3699199 | mirror | mirror inside the prism, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 1.8243355 | mirror | mirror inside the prism, surface 9 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.9 | air | surface 10 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 20.78 | air | field mask, the picture in between, surface 11 in the patent |
| 18 | ideal lens | infinity | 36.88 | air | focal length 21, stands for the eyepiece, surface 12 in the patent |
| 19 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.395800E-04 | -1.104800E-04 | 3.220600E-06 |
| 4 | 0 | 0.0013132 | -9.601600E-05 | 3.531700E-06 |

| term | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.036931 | -1.253700E-04 | 6.713700E-04 | 0.0048422 | 0.0014423 |
| x^1 y^1 | 0.0024034 | 7.489700E-04 | 4.299700E-04 | -3.306500E-04 | -0.002718 |
| x^0 y^2 | -0.038156 | 1.776100E-04 | -0.0012873 | -4.949000E-05 | -0.027696 |
| x^3 y^0 | 5.018300E-04 | 1.838700E-04 | 1.085800E-04 | -3.168700E-04 | -0.0045148 |
| x^2 y^1 | -5.556200E-04 | -1.927200E-04 | 8.374400E-05 | 2.307700E-04 | 0.001426 |
| x^0 y^3 | 2.495500E-04 | 8.926700E-05 | 1.023100E-04 | -3.818500E-04 | -0.0011338 |
| x^4 y^0 | -7.624600E-04 | 1.068300E-04 | -9.638700E-05 | 8.674600E-06 | 2.553700E-04 |
| x^3 y^1 | -1.163800E-04 | -1.221800E-05 | 4.061200E-05 | -3.879000E-06 | -3.022700E-04 |
| x^2 y^2 | -6.340600E-04 | 1.616400E-04 | -9.005800E-05 | 8.712300E-05 | -5.782000E-04 |
| x^1 y^3 | 1.578200E-05 | 9.210200E-06 | 7.392700E-06 | 8.905600E-05 | 7.948700E-04 |
| x^0 y^4 | 1.147500E-04 | 8.266100E-05 | -3.318700E-05 | 2.565600E-04 | 6.597000E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 0.01 | -0.01 | 0 | 0 | decenter first |
| 8 | 0 | -0.010637 | 45.01 | 0 | 0 | decenter first |
| 10 | 0 | 4.8224682 | -90 | 0 | 0 | decenter first |
| 12 | 0 | 4.3557778 | 45 | -45 | 0 | decenter first |
| 14 | -1.8384776 | 0.02 | 0 | -45 | 0 | decenter first |
| 16 | 0.01 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (14.19, 0) | 0.4 |  | 0.036 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 21.36) and (0, -21.36) | 0.4 |  | 0.065 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (6.01, 0) | 0.96 |  | 0.029 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 9.26) and (0, -9.26) | 0.96 |  | 0.051 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The angles about the y axis are counted the other way round here. Only so do the prism faces
  meet the light and the picture is sharp.
- The patent gives only the distance of the eyepiece (OCL) from the field mask and from the eye.
  The text says that its focal length is 21.0 mm, and so an ideal lens with this focal length
  stands in its place.
- Fields: the text prints 14.19° and 21.36° for the wide end. For the other two positions they
  were calculated for the same field at the eye, with the printed magnification 0.96 at the long
  end and about 0.62 (the square root of the product) in the middle.
- Traced magnification in x and y: 0.375 and 0.354; 0.592 and 0.576; 0.939 and 0.924. The light of
  each point leaves within 0.02 to 0.09 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
