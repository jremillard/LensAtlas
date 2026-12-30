# Folded camera lens with freeform prisms, 3.43 mm, F/2.8

- lens: US6185046B1/example-1
- source: US6185046B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them. By Olympus, from the patent "Multiple prism image forming optical system".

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

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 7.7993861 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.6313539 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.2306714 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 18.51 | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.7 | air | surface 6 in the patent |
| 12 | sphere | infinity | 0.7 | air | stop, surface 7 in the patent |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | -44.4 | 1.9476973 | 1.4924 / 57.6 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -2.3769719 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 1.2010217 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | air | surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 1.19 | air | surface 13 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | 0 | 5.447000E-05 |
| 15 | 0 | -2.484300E-04 |

| term | surface 3 | surface 5 | surface 7 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.020178 | 0.027942 | 0.029165 | -0.026133 | 0.0085536 | 0.02046 |
| x^0 y^2 | 0.021872 | 0.023972 | 0.020568 | -0.018692 | 0.0020145 | 0.021655 |
| x^2 y^1 | -5.420000E-04 | 2.150700E-04 | 7.704700E-04 | 0.0041306 | 0.0039785 | 0.0032349 |
| x^0 y^3 | -3.372500E-04 | -2.778400E-04 | 2.620700E-05 | -9.826900E-04 | -0.0053766 | 0.0091861 |
| x^4 y^0 | 1.200900E-05 | 8.007700E-05 | 2.755700E-06 | -1.358400E-04 | -2.082400E-04 | 0.0038953 |
| x^2 y^2 | 1.860000E-04 | 2.090600E-04 | 4.386800E-05 | -7.499100E-04 | -0.0021686 | -0.0033305 |
| x^0 y^4 | 1.949200E-04 | 2.670800E-04 | 1.680600E-06 | -6.484300E-05 | 2.682000E-07 | -0.0011245 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -18.82 | 0 | 0 | decenter first |
| 4 | 0 | -1.7284609 | 44.65 | 0 | 0 | decenter first |
| 6 | 0 | 7.9397418 | -1.81 | 0 | 0 | decenter first |
| 8 | 0 | 2.1842075 | -52.83 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 28.81 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -18.04 | 0 | 0 | decenter first |
| 16 | 0 | -0.4134916 | -20.01 | 0 | 0 | decenter first |
| 18 | 0 | -1.4793595 | 4.89 | 0 | 0 | decenter first |
| 20 | 0 | -0.904183 | 44.36 | 0 | 0 | decenter first |
| 22 | 0 | 0 | -11.2 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.08 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.3) | 1.2 | mm | 0.096 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.007 mm (rms diameter).
- Focal length: 3.43 mm in x is printed. The patent takes it from the height and the angle of the
  picture. A ray close to the axial ray gives 3.48 mm (in y 3.38 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
