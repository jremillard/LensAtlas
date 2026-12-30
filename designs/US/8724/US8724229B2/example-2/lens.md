# Eyepiece for a head-worn display with a freeform prism and a freeform lens, 16.16 mm

- lens: US8724229B2/example-2
- source: US8724229B2
- example: Example 2, in text.md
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
- Stop: surface 2.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (13.75, 0), (0, 20), (0, -20),
  (27.5, 0), (27.5, 20), (27.5, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | sphere | infinity | 12 | air | stop, surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.133286 | 1.5254 / 56.2 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0.2775572 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 6.5898921 | 1.5254 / 56.2 | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -11.0443478 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 7.2265408 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 1.5104175 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.74 | 1.5163 / 64.1 | surface 9 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 3.276400E-04 | 9.605800E-04 | -0.0048978 | -0.014671 | -0.0048978 | -0.058796 |
| x^0 y^2 | -0.0093389 | -0.0087157 | -0.0081731 | -0.014589 | -0.0081731 | -0.0082019 |
| x^2 y^1 | 0.0015877 | 2.526300E-05 | 3.577700E-04 | 3.236100E-04 | 3.577700E-04 | -0.0015847 |
| x^0 y^3 | 0.0014204 |  | 2.989700E-04 | 2.125400E-04 | 2.989700E-04 | -0.0044478 |
| x^4 y^0 | -1.064300E-04 | -1.235000E-04 | -5.334500E-05 | -9.601200E-06 | -5.334500E-05 | 7.588900E-04 |
| x^2 y^2 | -2.251000E-05 | -3.076000E-05 | -9.362300E-06 | -1.171500E-05 | -9.362300E-06 | 6.032600E-04 |
| x^0 y^4 | 4.432600E-05 | 2.805200E-05 | 1.896900E-05 | -4.796100E-06 | 1.896900E-05 | 5.049200E-04 |
| x^4 y^1 |  | 7.441400E-07 | -3.643400E-07 | -3.268200E-08 | -3.643400E-07 | 4.726400E-05 |
| x^2 y^3 |  | 6.258600E-06 | 5.732200E-07 | 8.624000E-07 | 5.732200E-07 | 1.829300E-05 |
| x^0 y^5 |  | 4.098000E-06 | 4.087900E-07 | 4.643000E-08 | 4.087900E-07 | 1.489900E-06 |
| x^6 y^0 |  |  | 1.934500E-08 |  | 1.934500E-08 | -4.119900E-06 |
| x^4 y^2 |  |  | 6.298300E-08 |  | 6.298300E-08 | -5.224900E-09 |
| x^2 y^4 |  |  | 2.585100E-08 |  | 2.585100E-08 | -6.642100E-06 |
| x^0 y^6 |  |  | 2.638600E-09 |  | 2.638600E-09 | -4.662500E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -6.45 | 0 | 0 | decenter first |
| 5 | 0 | 0.44316 | -3.65 | 0 | 0 | decenter first |
| 7 | 0 | 9.4274208 | -10.14 | 0 | 0 | decenter first |
| 9 | 0 | -10.2528934 | 32.25 | 0 | 0 | decenter first |
| 11 | 0 | 5.1546951 | -32.25 | 0 | 0 | decenter first |
| 13 | 0 | -0.6928265 | -46.96 | 0 | 0 | decenter first |
| 15 | 0 | 2.3162986 | 4.22 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length in y | H / (n sin) of the angle between the ray at height H and the axial ray, in the cover glass of the display | 16.16 | mm | 0.02 | printed | text, description of the examples |
| center | place where the ray through the middle of the pupil, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table runs from the eye to the display; the light runs the other way. Rays through the full
  pupil of 4 mm were traced to the display. In the middle and for half the field they meet within
  0.05 to 0.08 mm (rms diameter), at the edges of the field given here within 0.21 mm.
- The printed focal lengths belong to the light inside the cover glass of the display: H / sin of
  the angle in the glass, divided by its index of 1.5163.
- The horizontal field of 55 degrees is printed. The vertical field is not; plus and minus 20
  degrees are assumed here.
- A face that is used more than once has a row for each pass.
- The focal length in x is printed as 11.43 mm, but the table gives 12.46 mm. The focal length in
  y fits. No single changed number of the table gives both the printed value and a sharp picture,
  so 11.43 is taken for a mistake and is not compared.
- Decentration (2) is printed with the angle beta = 3.00 degrees. All other numbers are the same
  on the left and the right side, and with 3 degrees the picture is 0.35 mm beside the middle of
  the display. So 0 is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
