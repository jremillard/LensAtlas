# Eyepiece for a head-worn display with a freeform prism and two mirrors, 23.97 mm

- lens: US6501602B2/example-5
- source: US6501602B2
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 23.97
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism with free curved faces, two curved mirrors in air behind it, and one small display
for both eyes. The mirrors are lighter than a second prism. The light path is not in one plane: it
turns sideways as well. By Olympus, from the patent "Image display apparatus having three-
dimensionally decentered optical path".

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
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.23 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -96.38 | 10.7352773 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -16.2357236 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -96.38 | 4.8790078 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 26.2268976 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 22.2796975 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -28.0439166 | mirror | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.371400E-06 | 4.367200E-09 |
| 7 | 0 | -5.371400E-06 | 4.367200E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.010699 | -0.036042 | 0.011832 | -0.0069392 |
| x^1 y^1 | -6.984900E-04 | 0.0059122 | -1.248000E-04 | -0.0025128 |
| x^0 y^2 | -0.0091913 | -0.021452 | 0.0064461 | -0.011683 |
| x^3 y^0 | -1.557700E-05 | -0.0028054 | -2.962700E-05 | 2.309200E-05 |
| x^2 y^1 | 7.422100E-06 | 0.0029833 | 2.865200E-05 | -5.414200E-05 |
| x^1 y^2 | 5.865400E-06 | -3.749400E-04 | -1.468500E-05 | 2.657700E-05 |
| x^0 y^3 | 4.685600E-05 | -9.466800E-05 | -1.467100E-05 | -1.030100E-04 |
| x^4 y^0 | -2.607000E-06 | 3.788300E-05 | 2.728800E-06 | 5.181800E-06 |
| x^3 y^1 | 1.318200E-06 |  | 3.505200E-07 | -1.800500E-07 |
| x^2 y^2 | -3.589300E-06 | 3.023900E-04 | 2.685800E-06 | 3.497300E-06 |
| x^1 y^3 | 2.807300E-07 |  | 1.318500E-06 | 5.674800E-07 |
| x^0 y^4 | -1.693100E-06 | 7.645500E-05 | 2.209500E-06 | 1.341500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 2.06 | 11.87 | -8.95 | -3.11 | 0 | decenter first |
| 4 | -1.8102441 | -13.6789231 | 30.3374508 | -2.3871032 | -1.5764304 | decenter first |
| 6 | 0.9589563 | 6.4123148 | -30.3985889 | 1.2628117 | 2.5667743 | decenter first |
| 8 | 0.8159029 | 6.2108119 | -48.1452513 | -4.7393319 | 2.3324063 | decenter first |
| 10 | 7.8452636 | 2.3991002 | -167.26979 | -9.0649422 | 1.4986317 | decenter first |
| 12 | 3.0734882 | -7.0300105 | 31.0270406 | 14.4870711 | -1.2769393 | decenter first |
| 14 | -3.4743797 | 6.6524755 | -165.6582672 | 12.0346975 | 2.1885208 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.358 | mm | 0.18 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table of the surfaces in the patent marks surfaces 5 and 6 as mirrors (RE). The text says
  that the light leaves the prism through surface 5 and that surfaces 6 and 7 are the two mirrors
  in air. This was used.
- Misprint: the patent prints C_6 of surface 3 as -9.1913 x 10^-8. In the other examples it is
  near 10^-2. -9.1913 x 10^-3 is used.
- Misprint: the patent prints C_6 of surface 5 as 2.1452 x 10^-2. With it the picture is blurred
  by 0.1 to 0.3 mm. With a minus sign it is sharp, so this is used. No other single change does
  this.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.061 mm (rms diameter).
- Focal length: the patent prints none for this example. 23.97 mm was traced with a ray close to
  the axial ray (in y it is 23.93 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
