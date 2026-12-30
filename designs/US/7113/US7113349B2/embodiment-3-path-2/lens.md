# Receiving lens for light signals with a freeform prism, 132.8 mm

- lens: US7113349B2/embodiment-3-path-2
- source: US7113349B2
- example: Third embodiment, optical path 2, in text.md
- type: telescope, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 132.8
- half_field_deg: 0.7
- wavelength_um: 0.58756
- reading: AI

## Description

A receiving lens for light signals that go through free air, such as laser links between
buildings. A plastic prism with free curved faces gathers a wide beam of light and brings it to a
sensor. By Olympus, from the patent "Decentering optical system and optical system using the
same".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 40.
- Fields, field angle in deg as (x, y): (0, 0), (0, 0.5), (0, -0.5), (0.5, 0), (0.5, 0.5), (0.5,
  -0.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 21.22 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 28.9545108 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -31.1810822 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 30.9492952 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 36.0850105 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0033917 | -0.0034159 | -0.0033917 | -6.654100E-04 |
| x^0 y^2 | -8.843500E-04 | -0.0024612 | -8.843500E-04 | 0.0021959 |
| x^2 y^1 | -7.546300E-05 | -1.912300E-05 | -7.546300E-05 | 7.206000E-05 |
| x^0 y^3 | -8.374900E-06 | -3.247800E-06 | -8.374900E-06 | -1.818100E-05 |
| x^4 y^0 |  | -4.605200E-08 |  | 6.262900E-07 |
| x^2 y^2 |  | 1.406000E-07 |  | -5.636500E-07 |
| x^0 y^4 |  | -8.619900E-09 |  | 1.870700E-07 |
| x^4 y^1 |  | -2.526300E-10 |  | -1.499800E-07 |
| x^2 y^3 |  | -2.880100E-09 |  | 4.452200E-08 |
| x^0 y^5 |  | -3.702900E-10 |  | 1.281600E-07 |
| x^6 y^0 |  | 1.866300E-12 |  | 7.121500E-09 |
| x^4 y^2 |  | 1.113600E-11 |  |  |
| x^2 y^4 |  | 4.158500E-11 |  |  |
| x^0 y^6 |  | 5.337600E-12 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.82 | -11.65 | 0 | 0 | decenter first |
| 4 | 0 | -11.9939445 | 28.28 | 0 | 0 | decenter first |
| 6 | 0 | -3.1557116 | -28.28 | 0 | 0 | decenter first |
| 8 | 0 | 57.1067591 | -38.35 | 0 | 0 | decenter first |
| 10 | 0 | 22.2115019 | -37.3 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 132.8 | mm | 1.3 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 137.6 | mm | 5 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.26 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the stop meets the image 0.17 mm beside the middle
  of the image plane as the patent places it. The picture is sharp, so one of the printed tilts or
  shifts may be off by a digit; it could not be found which one.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.037 to
  0.112 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Table 1 of the patent prints F/D 3.32 in x and 3.44 in y with D = 40 mm. In this path the light
  leaves the prism through its third face, which is a half mirror.
- The light has a wavelength of 780 nm, where the text gives an index of 1.519 for the prism. The
  table and the printed focal lengths are for the index 1.5254 of the d line, so that is used
  here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
