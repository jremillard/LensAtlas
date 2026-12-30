# Folded camera lens with freeform prisms, 7.75 mm, F/2.8

- lens: US6464363B1/example-3
- source: US6464363B1
- example: Example 3, in text.md
- type: camera lens, folded
- elements: 2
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
| 1 | sphere | infinity | 1.75 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 1.5589172 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.4845251 | 1.4973 / 69.2 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -1.4845251 | mirror | mirror that changes its shape, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -2.8930886 | 1.5254 / 56.2 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 1.7686299 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0.7750624 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air | surface 8 in the patent |
| 16 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 9 in the patent |
| 17 | sphere | infinity | 0.5 | air | surface 10 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.10567 | 0.26681 | -0.0054617 | 0.26681 | -0.0055017 | -0.084794 |
| x^0 y^2 | 0.031074 | 0.050531 | -0.016352 | 0.050531 | 4.553400E-04 | 0.055699 |
| x^2 y^1 | -2.496100E-04 | 0.045698 | -0.0013703 | 0.045698 | -9.024800E-04 |  |
| x^0 y^3 | -0.0062205 | 0.0025319 | -4.931500E-04 | 0.0025319 | 6.972700E-06 |  |
| x^4 y^0 | 0.002548 | 0.032281 | 5.047000E-04 | 0.032281 | 1.815400E-04 |  |
| x^2 y^2 | 0.0010409 | 0.0081706 | 7.851400E-05 | 0.0081706 | -1.539800E-07 |  |
| x^0 y^4 | -8.707600E-04 | 7.666000E-04 | -1.238500E-04 | 7.666000E-04 | -2.166200E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -4.06 | 0 | 0 | decenter first |
| 4 | 0 | -0.0705501 | -31.02 | 0 | 0 | decenter first |
| 6 | 0 | -1.0181283 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 1.0181283 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -3.9803063 | 7.78 | 0 | 0 | decenter first |
| 12 | 0 | -1.5880643 | 45.51 | 0 | 0 | decenter first |
| 14 | 0 | 0.0760146 | -5.77 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 7.75 | mm | 0.97 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 7.75 | mm | 0.61 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.048 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The table is for a far object, position 1 of the patent. For objects at 1000 mm the patent
  prints other coefficients of the mirror that changes its shape and leaves the rest as it is.
- The space between the prism and the mirror is filled with a liquid of index 1.4973. The table
  calls the face at the second pass FFS3 with the place of FFS2. It is the same face as FFS2, as
  the second position shows.
- The second position is not sharp as printed: C_6 of the mirror has lost its minus sign and one
  term of FFS4 has another power. Position 1 is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
