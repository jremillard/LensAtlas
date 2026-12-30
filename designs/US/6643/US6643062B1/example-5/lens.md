# Zoom viewfinder with a freeform prism, 0.4 to 0.96 times

- lens: US6643062B1/example-5
- source: US6643062B1
- example: Example 5, in text.md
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
with free curved faces behind them (three mirror passes inside) folds the light and sets the
picture upright. The picture stands in a field mask behind the prism and is seen through an
eyepiece, for which the patent gives only an ideal lens. By Olympus, from the patent "Finder
optical system and image pickup apparatus using the same".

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
- Stop: surface 19, the pupil of the eye, diameter 4 in all positions.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|
| 1 | 9.35799 | 0.8 | 25.0 | 14.19 | 21.36 |
| 2 | 4.37801 | 3.8792 | 16.7 | 9.27 | 14.16 |
| 3 | 1.2 | 8.95799 | 11.0 | 6.01 | 9.26 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -21.44 | 1.2 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | sphere | 10.79 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 9.47 | 3 | 1.4924 / 57.6 | surface 3 in the patent |
| 4 | even asphere | -7.34 | d4 | air | surface 4 in the patent |
| 5 | sphere | infinity | 1.44 | air | surface 5 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.1473743 | 1.5254 / 56.2 | surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -5.5751761 | mirror | mirror inside the prism, surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 2.8303697 | mirror | mirror inside the prism, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -4.9927646 | mirror | mirror inside the prism, surface 9 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -0.4795233 | air | surface 10 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 21.22 | air | field mask, the picture in between, surface 11 in the patent |
| 18 | ideal lens | infinity | 38.49 | air | focal length 21, stands for the eyepiece, surface 12 in the patent |
| 19 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.277400E-04 | -2.623800E-05 | -5.740800E-06 |
| 4 | 0 | 9.505600E-05 | -6.243500E-05 | -1.273500E-06 |

| term | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.006622 | -0.0017484 | -0.006622 | -0.0072172 | -0.006622 |
| x^0 y^2 | 0.0014741 | 0.002869 | 0.0014741 | -0.0018257 | 0.0014741 |
| x^2 y^1 | 6.988800E-04 | 8.586900E-04 | 6.988800E-04 | 2.096000E-04 | 6.988800E-04 |
| x^0 y^3 | 1.158200E-04 | 8.002400E-05 | 1.158200E-04 | 2.794300E-04 | 1.158200E-04 |
| x^4 y^0 | 3.060200E-04 | 2.235100E-04 | 3.060200E-04 | 8.643900E-05 | 3.060200E-04 |
| x^2 y^2 | -6.903400E-05 | 2.687900E-05 | -6.903400E-05 | -7.719200E-05 | -6.903400E-05 |
| x^0 y^4 | -6.446000E-06 | 1.603600E-05 | -6.446000E-06 | -1.436100E-05 | -6.446000E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.64 | -0.23 | 0 | 0 | decenter first |
| 8 | 0 | -5.6426798 | 30.49 | 0 | 0 | decenter first |
| 10 | 0 | 3.2654574 | -30.49 | 0 | 0 | decenter first |
| 12 | 0 | 5.068679 | -30.14 | 0 | 0 | decenter first |
| 14 | 0 | -2.9622292 | 30.14 | 0 | 0 | decenter first |
| 16 | 0 | 5.101966 | -179.77 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (14.19, 0) | 0.4 |  | 0.024 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 21.36) and (0, -21.36) | 0.4 |  | 0.058 | printed | text, data of the example |
| m_x3 | magnification, tangent of the angle behind divided by the tangent in front | position 3, field (6.01, 0) | 0.96 |  | 0.0096 | printed | text, data of the example |
| m_y3 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 3, fields (0, 9.26) and (0, -9.26) | 0.96 |  | 0.022 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the coefficient x^0 y^4 of free-form surface FFS1 as -6.4460e-5. With it the
  picture is far from sharp. With -6.4460e-6 it is sharp in all three zoom positions, so the power
  of ten is a misprint, and the corrected number is used.
- The list of free-form surface FFS2 has the label C_6 twice. The second one, 8.5869e-4, stands in
  the place of C_8 (x^2 y) and is used there.
- The field mask is printed without a turn. The light runs backwards there after three mirrors, so
  its axis is turned by 180° here, as the patent prints it in example 3.
- The patent gives only the distance of the eyepiece (OCL) from the field mask and from the eye.
  The text says that its focal length is 21.0 mm, and so an ideal lens with this focal length
  stands in its place.
- Fields: the text prints 14.19° and 21.36° for the wide end. For the other two positions they
  were calculated for the same field at the eye, with the printed magnification 0.96 at the long
  end and about 0.62 (the square root of the product) in the middle.
- Traced magnification in x and y: 0.383 and 0.359; 0.606 and 0.587; 0.961 and 0.944. The light of
  each point leaves within 0.03 to 0.21 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
