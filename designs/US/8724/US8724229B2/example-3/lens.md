# Eyepiece for a head-worn display with a freeform prism and a freeform lens, 15.72 mm

- lens: US8724229B2/example-3
- source: US8724229B2
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 15.72
- half_field_deg: 32.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. A plastic lens and a plastic prism, both with free
curved faces, stand between the eye and a small liquid crystal display. The light is reflected
twice inside the prism, so the display can sit close to the head. By Olympus, from the patent
"Decentered optical system, and image display apparatus and imaging apparatus using the decentered
optical system".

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

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (13.75, 0), (0, 20), (0, -20),
  (27.5, 0), (27.5, 20), (27.5, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 1.369093 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0.722296 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.1383348 | 1.5254 / 56.2 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -12.005012 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 5.9050025 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 2.1784471 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.74 | 1.5163 / 64.1 | surface 8 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.010276 | 0.0096017 | -0.0036213 | -0.013282 | -0.0036213 | -0.032963 |
| x^0 y^2 | -0.0078644 | 0.0074822 | -0.0083483 | -0.014591 | -0.0083483 | -0.036739 |
| x^2 y^1 | 2.689400E-04 | 2.582600E-04 | 4.135400E-04 | 1.110200E-04 | 4.135400E-04 | 0.0023323 |
| x^0 y^3 | 0.0019581 |  | 2.257500E-04 | 1.644100E-04 | 2.257500E-04 | -0.0014919 |
| x^4 y^0 | -2.116700E-04 | -8.221200E-05 | -8.150600E-05 | -2.134500E-05 | -8.150600E-05 | 4.288700E-04 |
| x^2 y^2 | -1.950400E-05 | -8.334100E-05 | -7.270500E-06 | -4.387000E-06 | -7.270500E-06 | 5.540500E-04 |
| x^0 y^4 | 1.074500E-04 | 1.172200E-04 | 2.057800E-05 | -3.669100E-06 | 2.057800E-05 | 7.233200E-04 |
| x^4 y^1 |  | 2.467800E-06 | -9.377100E-06 | -1.803000E-07 | -9.377100E-06 | 2.238700E-06 |
| x^2 y^3 |  | -5.676000E-06 | -1.528300E-06 | 4.759600E-07 | -1.528300E-06 | -2.134600E-05 |
| x^0 y^5 |  | 6.984400E-06 | 3.791900E-07 | 1.531600E-07 | 3.791900E-07 | -3.412600E-05 |
| x^6 y^0 |  |  | 2.166800E-08 |  | 2.166800E-08 | -2.468900E-07 |
| x^4 y^2 |  |  | -3.350300E-07 |  | -3.350300E-07 | -1.631800E-06 |
| x^2 y^4 |  |  | -2.455300E-08 |  | -2.455300E-08 | -1.520200E-06 |
| x^0 y^6 |  |  | 1.646500E-09 |  | 1.646500E-09 | -8.067300E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -1.41 | 0 | 0 | decenter first |
| 4 | 0 | -0.0537051 | -5.22 | 0 | 0 | decenter first |
| 6 | 0 | 11.5840748 | -11.2 | 0 | 0 | decenter first |
| 8 | 0 | -11.4454478 | 30.92 | 0 | 0 | decenter first |
| 10 | 0 | 6.1509176 | -30.92 | 0 | 0 | decenter first |
| 12 | 0 | 0.2331219 | -46.98 | 0 | 0 | decenter first |
| 14 | 0 | -0.1909671 | 10.08 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / (n sin) of the angle between the ray at height H and the axial ray, in the cover glass of the display | 14.77 | mm | 0.073 | printed | text, description of the examples |
| f_y | focal length in y | H / (n sin) of the angle between the ray at height H and the axial ray, in the cover glass of the display | 15.72 | mm | 0.16 | printed | text, description of the examples |
| center | place where the ray through the middle of the pupil, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table runs from the eye to the display; the light runs the other way. Rays through the full
  pupil of 4 mm were traced to the display. In the middle and for half the field they meet within
  0.05 to 0.09 mm (rms diameter), at the edges of the field given here within 0.13 mm.
- The printed focal lengths belong to the light inside the cover glass of the display: H / sin of
  the angle in the glass, divided by its index of 1.5163.
- The horizontal field of 55 degrees is printed. The vertical field is not; plus and minus 20
  degrees are assumed here.
- A face that is used more than once has a row for each pass.
- The focal lengths follow within 0.8 %, less well than in example 1. The picture is sharp, so the
  table is taken as printed.
- Decentration (2) is printed with "beta 6.63" and a second "beta 0.00". The first one is alpha,
  as in the other examples.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
