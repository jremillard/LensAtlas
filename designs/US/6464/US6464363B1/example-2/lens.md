# Folded camera lens with freeform prisms, 7.75 mm, F/2.8

- lens: US6464363B1/example-2
- source: US6464363B1
- example: Example 2, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 7.75
- f_number: 2.8
- half_field_deg: 17.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small lens for an electronic camera. A mirror that changes its shape behind a plastic prism with
free curved faces focuses the picture, so no part moves. By Olympus, from the patent "Variable
mirror, optical apparatus and decentered optical system which include variable mirror, variable-
optical characteristic optical element or combination thereof".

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
- Entrance pupil diameter 2.768.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.92), (0, -10.92), (14.43, 0), (14.43,
  10.92), (14.43, -10.92).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.4567651 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.0905071 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -1.0905071 | mirror | mirror that changes its shape, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -4.015861 | 1.5254 / 56.2 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 2.11615 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0.9102618 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air | surface 8 in the patent |
| 16 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 9 in the patent |
| 17 | sphere | infinity | 0.5 | air | surface 10 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.061472 | -0.058777 | -0.024117 | -0.058777 | -0.012619 | 0.018447 |
| x^0 y^2 | -0.065206 | -0.04874 | -0.027676 | -0.04874 | -0.01167 | -0.041562 |
| x^2 y^1 | -0.022839 | -0.004338 | -0.0016249 | -0.004338 | -0.0030772 | -0.0096013 |
| x^0 y^3 | -0.016839 | -0.0025314 | -8.506700E-04 | -0.0025314 | -8.210700E-04 | 0.0094593 |
| x^4 y^0 | -0.0012295 | -2.716300E-04 | -3.795000E-05 | -2.716300E-04 | -4.783700E-05 | 0.0016389 |
| x^2 y^2 | -0.0048789 | -4.669600E-04 | -2.772000E-04 | -4.669600E-04 | 2.895400E-04 | 0.0029356 |
| x^0 y^4 | -0.0016701 | 2.303500E-04 | -1.092800E-04 | 2.303500E-04 | 2.782100E-04 | 0.0054875 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 4.99 | 0 | 0 | decenter first |
| 4 | 0 | 0.1442407 | -27.01 | 0 | 0 | decenter first |
| 6 | 0 | -0.8509373 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 0.8509373 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -3.2083734 | 20.26 | 0 | 0 | decenter first |
| 12 | 0 | -1.7858357 | 51.97 | 0 | 0 | decenter first |
| 14 | 0 | 0.2960126 | -18.14 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 7.75 | mm | 0.38 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 7.75 | mm | 0.089 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.021 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The table is for a far object, position 1 of the patent. For objects at 1000 mm and 100 mm the
  patent prints other coefficients of the mirror that changes its shape and leaves the rest as it
  is.
- The patent prints the coefficients of the first position with misprints: C_4 of FFS3 without its
  minus sign (+2.4117 x 10^-2), C_11 of FFS3 without a decimal point, and C_11 and C_13 of FFS2
  with 10^-3 where the second position has 10^-4. The values that fit the other positions are
  used; with them the picture is sharp.
- The table calls the face at the second pass FFS4 with the place of FFS2. It is the same face as
  FFS2, as the second position shows.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
