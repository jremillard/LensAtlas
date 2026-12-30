# Folded zoom lens with 14 freeform mirrors in glass blocks, 3.0x

- lens: US6842280B2/embodiment-8
- source: US6842280B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 3.62
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens from three blocks with curved mirrors inside (five, four and five of them). The second
and the third block move along one direction to zoom. A plate stands in front of the sensor. By
Canon, from the patent "Optical element and optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from the middle of the stop. The angle turns counterclockwise, from z towards +y. The shifts,
  tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = A/B + the sum of C_mn, with C_02 for y²,
  C_21 for x²y and so on (the first number is the power of x, the second that of y).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 42, plane.

| position | d14 | d25 | d38 | entrance pupil diameter | half field (deg) | half field x (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | -0.88 | -6.81 | 2.29 | 1.3 | 31.7 | 20.3 | 26.3 |
| 2 | -5.35 | -4.55 | 4.49 | 2.6 | 17.2 | 10.5 | 13.9 |
| 3 | -7.68 | -3.37 | 5.65 | 3.86 | 11.6 | 7.0 | 9.3 |

Position 1 is the wide end, 3 the telephoto end. The half field is that of the corner, with the angles in x and y after it.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2 | air | stop, surface 1 in the patent |
| 2 | sphere | -14.727 | 10.82 | 1.5725 / 57.76 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -8.4878298 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 5.972705 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -7.0464075 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 6.3640988 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -4.8256862 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -7.999 | d14 | air | surface 8 in the patent |
| 15 | sphere | -15.217 | -5.7 | 1.5725 / 57.76 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 6.7942324 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -6.5868311 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 6.4959343 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -4.9846928 | mirror | mirror inside the prism, surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | 8.191 | d25 | air | surface 14 in the patent |
| 26 | sphere | -51.658 | -7 | 1.5725 / 57.76 | surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 8.6408228 | mirror | mirror inside the prism, surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | -7.0786155 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 7.8779572 | mirror | mirror inside the prism, surface 18 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | -6.7159841 | mirror | mirror inside the prism, surface 19 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 6.0208363 | mirror | mirror inside the prism, surface 20 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | sphere | 6.898 | d38 | air | surface 21 in the patent |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | infinity | 4 | 1.51633 / 64.15 | surface 22 in the patent |
| 41 | sphere | infinity | 1 | air | surface 23 in the patent |
| 42 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 17 | surface 19 | surface 21 | surface 23 | surface 28 | surface 30 | surface 32 | surface 34 | surface 36 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0352403 | -0.0618233 | -0.0447169 | -0.0352443 | -0.0330317 | 6.980520E-04 | -0.0286382 | 0.0130724 | -0.091263 | 0.0589085 | -0.0290095 | 0.0279447 | 0.00347409 | 0.011119 |
| x^0 y^2 | -0.0194302 | 9.177790E-05 | -0.017988 | -0.00801208 | -0.0251729 | 0.019348 | -0.0177224 | 0.0278627 | -0.0352058 | 0.0189481 | -0.0082764 | 0.0149383 | -0.00278032 | 0.0264689 |
| x^2 y^1 | 3.343130E-04 | 0.00156326 | -3.434090E-05 | 0.00310102 | 1.884060E-04 | -0.00176685 | -0.00167811 | 0.00235448 | 0.00497992 | 7.924830E-04 | -0.00854262 | -6.678560E-04 | -0.00129009 | -7.428100E-04 |
| x^0 y^3 | -6.050050E-05 | -6.222850E-05 | -2.196760E-04 | -7.499910E-04 | -2.075970E-04 | -4.466520E-04 | -8.522610E-04 | 1.489860E-05 | 0.00206469 | 3.769130E-04 | 4.984650E-04 | 3.454130E-04 | 3.052300E-04 | 9.291690E-05 |
| x^4 y^0 | -6.857300E-05 | 3.434230E-04 | -1.420440E-04 | -0.00133235 | -2.652980E-05 | -1.020430E-04 | -8.741840E-07 | 4.995840E-04 | -1.071440E-04 | 1.602510E-04 | -2.964320E-04 | -1.094440E-05 | -1.811130E-05 | -4.370730E-05 |
| x^2 y^2 | -5.506800E-05 | -5.945890E-04 | -1.022030E-04 | -0.00105389 | -8.461740E-05 | -2.875440E-04 | -1.734600E-05 | 0.00141561 | -5.251790E-04 | 1.714360E-04 | -8.355010E-04 | 9.576760E-05 | 6.740710E-05 | 3.832960E-05 |
| x^0 y^4 | -2.647400E-05 | -1.204120E-04 | -4.201660E-05 | -1.179000E-04 | -2.438970E-05 | 1.410040E-06 | -1.403300E-04 | 1.130380E-04 | 9.309150E-05 | 2.954320E-05 | 4.179110E-05 | 7.146020E-05 | 1.341080E-04 | 1.945550E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -32.01 | 0 | 0 | decenter first |
| 5 | 0 | -5.2961255 | 16.44 | 0 | 0 | decenter first |
| 7 | 0 | -6.7301408 | 17.74 | 0 | 0 | decenter first |
| 9 | 0 | -4.1898139 | 12.24 | 0 | 0 | decenter first |
| 11 | 0 | -5.9225625 | 14.26 | 0 | 0 | decenter first |
| 13 | 0 | -2.6387029 | -28.67 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 18 | 0 | 3.1651867 | 5 | 0 | 0 | decenter first |
| 20 | 0 | 3.8021251 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 3.7546955 | -5 | 0 | 0 | decenter first |
| 24 | 0 | 2.3244004 | 25 | 0 | 0 | decenter first |
| 27 | 0 | 0 | 28.09 | 0 | 0 | decenter first |
| 29 | 0 | -4.6150061 | -16.85 | 0 | 0 | decenter first |
| 31 | 0 | -7.0652744 | -10.94 | 0 | 0 | decenter first |
| 33 | 0 | -5.3188242 | -13.81 | 0 | 0 | decenter first |
| 35 | 0 | -7.4059744 | -17.16 | 0 | 0 | decenter first |
| 37 | 0 | -3.5706484 | 30.65 | 0 | 0 | decenter first |
| 39 | 0 | -0.0007994 | 0.02 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.022 to
  0.049 mm (rms diameter), at the wide end.
- Focal length: the patent prints none for it. 3.62 mm was traced with a ray close to the middle
  ray at the wide end (in y it is 3.66 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
