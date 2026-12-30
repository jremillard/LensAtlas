# Eyepiece for a head-worn display with a freeform prism and a freeform lens, 16.16 mm

- lens: US8724229B2/example-1
- source: US8724229B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 16.16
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
| 3 | XY polynomial | infinity | 2.2778853 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.7018351 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.687144 | 1.5254 / 56.2 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -14.8209799 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.1475478 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 1.3210175 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.74 | 1.5163 / 64.1 | surface 8 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0027575 | -0.0086565 | -0.0023982 | -0.011575 | -0.0023982 | -0.039163 |
| x^0 y^2 | -0.019277 | -0.007998 | -0.0055033 | -0.014583 | -0.0055033 | -0.039905 |
| x^2 y^1 | -2.490300E-04 | 1.386400E-05 | 3.428200E-06 | 7.704100E-05 | 3.428200E-06 | 0.0022968 |
| x^0 y^3 | 0.0020434 | 2.819900E-04 | 2.603200E-04 | 1.918000E-04 | 2.603200E-04 | -0.0010478 |
| x^4 y^0 | -4.190100E-05 | 4.527000E-05 | -6.304600E-05 | -1.530100E-05 | -6.304600E-05 | 4.036300E-04 |
| x^2 y^2 | -1.372700E-04 | -7.957600E-05 | -2.699400E-05 | -1.266200E-05 | -2.699400E-05 | 5.062600E-04 |
| x^0 y^4 | -5.483100E-05 | 7.932000E-06 | 1.536200E-05 | -5.762900E-06 | 1.536200E-05 | 4.799100E-04 |
| x^4 y^1 |  | -3.780900E-06 | -3.003800E-06 | 1.614000E-07 | -3.003800E-06 | 1.924900E-05 |
| x^2 y^3 |  | -5.261500E-06 | 6.910900E-08 | 6.153700E-07 | 6.910900E-08 | -5.631300E-05 |
| x^0 y^5 |  | 1.270600E-06 | 3.573600E-07 | -1.353900E-07 | 3.573600E-07 |  |
| x^6 y^0 |  | -1.106100E-07 | 8.946400E-08 | 8.538300E-09 | 8.946400E-08 |  |
| x^4 y^2 |  | -5.956000E-09 | 2.409600E-08 | -3.887300E-10 | 2.409600E-08 |  |
| x^2 y^4 |  | 9.153200E-09 | 2.084500E-08 | -4.783500E-08 | 2.084500E-08 |  |
| x^0 y^6 |  | 1.025300E-07 | 3.463800E-09 | -1.127900E-08 | 3.463800E-09 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -12.16 | 0 | 0 | decenter first |
| 4 | 0 | -0.3476186 | -12.84 | 0 | 0 | decenter first |
| 6 | 0 | 12.2152469 | -2.55 | 0 | 0 | decenter first |
| 8 | 0 | -15.3314222 | 38.82 | 0 | 0 | decenter first |
| 10 | 0 | 7.7529964 | -38.82 | 0 | 0 | decenter first |
| 12 | 0 | -0.9286851 | -47.6 | 0 | 0 | decenter first |
| 14 | 0 | -0.1049423 | 6.53 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / (n sin) of the angle between the ray at height H and the axial ray, in the cover glass of the display | 14.95 | mm | 0.02 | printed | text, description of the examples |
| f_y | focal length in y | H / (n sin) of the angle between the ray at height H and the axial ray, in the cover glass of the display | 16.16 | mm | 0.02 | printed | text, description of the examples |
| center | place where the ray through the middle of the pupil, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table runs from the eye to the display; the light runs the other way. Rays through the full
  pupil of 4 mm were traced to the display. In the middle and for half the field they meet within
  0.06 to 0.09 mm (rms diameter), at the edges of the field given here within 0.12 mm.
- The printed focal lengths belong to the light inside the cover glass of the display: H / sin of
  the angle in the glass, divided by its index of 1.5163.
- The horizontal field of 55 degrees is printed. The vertical field is not; plus and minus 20
  degrees are assumed here.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
