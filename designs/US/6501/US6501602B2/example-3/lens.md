# Eyepiece for a head-worn display with freeform prisms, 25.61 mm

- lens: US6501602B2/example-3
- source: US6501602B2
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.61
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

Two plastic prisms with free curved faces and one small display for both eyes. The light path is
not in one plane: it turns sideways as well. By Olympus, from the patent "Image display apparatus
having three-dimensionally decentered optical path".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5), (-10, 0), (-10, 7.5), (-10, -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -58.97 | 7.1266 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.3994526 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -58.97 | 5.8365669 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.5017641 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -27.4954326 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 23.2930352 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -26.8987199 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 1.92 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 5.257200E-06 | -1.996200E-09 |
| 7 | 0 | 5.257200E-06 | -1.996200E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.010795 | 0.009243 | -0.010646 | 0.0089222 | -0.012726 | -0.053381 |
| x^1 y^1 | -1.979300E-04 | 0.0086207 | 0.010203 | 2.022300E-04 | -7.042800E-04 |  |
| x^0 y^2 | -0.011386 | 0.025468 | -0.062493 | 0.0072938 | -0.011654 | -0.032665 |
| x^3 y^0 | -9.889300E-08 | -0.0016903 | 9.794400E-04 | -8.890600E-05 | 5.816700E-06 |  |
| x^2 y^1 | 2.079200E-05 | -0.0011955 | -0.001874 | -1.037000E-05 | -2.036000E-04 |  |
| x^1 y^2 | 2.274000E-06 | -0.0013318 | 9.300200E-04 | -3.557500E-05 | 1.800400E-05 |  |
| x^0 y^3 | 6.994700E-05 | -4.070200E-04 | -7.554300E-05 | -6.467900E-06 | -2.140000E-04 |  |
| x^4 y^0 | 1.622500E-06 | 1.737700E-04 | -2.725900E-04 | -1.389400E-05 | -5.057300E-06 | -2.285700E-05 |
| x^3 y^1 | 9.167300E-07 |  | 5.439300E-05 | -2.946300E-06 | 4.389000E-06 |  |
| x^2 y^2 | 6.575100E-07 | 2.666700E-04 | -2.293100E-04 | -8.615400E-06 | -4.190000E-06 | 3.776200E-05 |
| x^1 y^3 | 4.383100E-07 |  | 1.949500E-05 | 7.783300E-07 | 3.546200E-06 |  |
| x^0 y^4 | -1.231900E-06 | -4.830500E-05 | 7.527800E-05 | -6.394500E-06 | -5.199200E-08 | -3.323700E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0.91 | 8.31 | -13.35 | -1.2 | 0 | decenter first |
| 4 | -0.8609406 | -9.9395902 | 32.8328798 | -1.8818364 | -0.6514235 | decenter first |
| 6 | 0.4358095 | 4.4930669 | -32.8603797 | 1.2277431 | 1.5679706 | decenter first |
| 8 | 0.6923837 | 8.1495086 | -60.0730378 | 3.7692633 | 1.0415695 | decenter first |
| 10 | 0.0022565 | -0.0694814 | -170.0877985 | 2.8427621 | -0.5454167 | decenter first |
| 12 | 0.965644 | -0.3725842 | 18.282197 | 1.5658682 | -0.0878576 | decenter first |
| 14 | 1.5119323 | -8.0633969 | 32.0236993 | 5.7582682 | 0.6942791 | decenter first |
| 16 | -1.447479 | 6.1647201 | -166.8289613 | 6.6811954 | -1.5595715 | decenter first |
| 18 | 0 | 0 | 0 | 0 | 3.63 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.027 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.358 | mm | 0.17 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Read by meaning: the text of the patent writes C_5 where C_6 must stand in the lists of surfaces
  8 (-1.1654 x 10^-2) and 9 (-3.2665 x 10^-2).
- Misprint: the patent prints C_15 of surface 3 as -1.2319 x 10^-5. With it the picture is blurred
  by 0.5 mm away from the middle. With -1.2319 x 10^-6 it is sharp, so this is used. No other
  single change does this.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.049 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.61 mm was traced with a ray close to
  the axial ray (in y it is 25.83 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
