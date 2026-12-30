# Zoom viewfinder with a free-form eyepiece prism, magnification 0.40 to 1.03, example 3

- lens: US6078411A/example-3
- source: US6078411A
- example: Example 3, in text.md
- type: viewfinder, zoom, freeform prism
- elements: 5
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A whole zoom viewfinder for a camera by Olympus. Lenses in front move against each other and form
a picture inside the finder. A roof prism stands in front of this picture. Behind it a second
prism with two free-form mirrors works as the eyepiece. The free-form shapes correct the errors
that the tilted mirrors make.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the angle of each
  mirror against that ray. After a mirror the axis follows the reflected ray, so it turns by twice
  the angle. Angles count counterclockwise. The shifts, tilts and distances here were calculated
  from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients of z = C_5 y² + C_6 x y + C_7 x² + C_8 y³
  + C_9 x y² + C_10 x² y + C_11 x³ and so on.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 20.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | d6 | half field (deg) | half field x and y (deg) |
|---|---|---|---|---|---|
| 1 | 9.759 | 3.726 | 1.16 | 32.33 | 27.917 x 19.089 |
| 2 | 4.303 | 2.333 | 4.585 | 20.81 | 17.459 x 12.051 |
| 3 | 1.225 | 1.2 | 9.675 | 13.06 | 10.826 x 7.489 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -22.9639 | 1.18 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | sphere | 7.7308 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 4.5741 | 1.85 | 1.4924 / 57.6 | surface 3 in the patent |
| 4 | sphere | 9.3319 | d4 | air | surface 4 in the patent |
| 5 | even asphere | -80.4163 | 3 | 1.4924 / 57.6 | surface 5 in the patent |
| 6 | even asphere | -5.6384 | d6 | air | surface 6 in the patent |
| 7 | sphere | infinity | 6.75 | 1.5254 / 55.8 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -5.663119 | mirror | mirror inside the prism, roof edge, entered as one flat mirror, surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -1 | air | surface 9 in the patent |
| 12 | sphere | infinity | 0 | air | first image, surface 10 in the patent |
| 13 | sphere | -13.9385 | -13 | 1.5254 / 55.8 | surface 11 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 5.9380455 | mirror | mirror inside the prism, surface 12 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -8.660254 | mirror | mirror inside the prism, surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 15 | -17.5 | air | surface 14 in the patent |
| 20 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.921590E-04 | 4.176700E-06 | -5.407380E-07 | 9.729130E-09 |
| 3 | 0 | -6.591850E-04 | -9.327100E-05 | 1.242810E-05 | -6.313940E-07 |
| 5 | 0 | -0.00313312 | -5.002760E-05 | -2.378040E-05 | 1.287600E-06 |
| 6 | 0 | -6.923390E-04 | -5.072370E-05 | -7.355940E-07 | 1.498000E-07 |

| term | surface 15 | surface 17 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 0.0056946 | -0.0031342 |
| x^0 y^2 | 0.0032245 | -0.0031288 |
| x^2 y^1 | 3.624700E-04 | 1.909400E-04 |
| x^0 y^3 | -1.235500E-04 | -5.051800E-05 |
| x^4 y^0 | -1.138300E-04 | -3.433500E-05 |
| x^2 y^2 | -2.526200E-04 | -6.845900E-05 |
| x^0 y^4 | -6.289500E-05 | -1.695100E-05 |
| x^4 y^1 | -1.852700E-05 | -1.052000E-05 |
| x^2 y^3 | -1.252700E-05 | -8.419400E-06 |
| x^0 y^5 | -3.756300E-07 | -1.876100E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | -36 | 0 | 0 | decenter first |
| 10 | 0 | -4.1144968 | -36 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -24 | 0 | 0 | decenter first |
| 16 | 0 | 2.6437882 | -54 | 0 | 0 | decenter first |
| 18 | 0 | -5 | -30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| axis_angle | angle under which the ray straight through the middle leaves | position 1, field (0, 0) | 0 | deg | 0.02 | printed | the table counts along the middle ray to the eye point |

## Printed but not compared

- Magnification and power at the eye: not printed. The table prints f_1/f_w, the ratio of the
  focal lengths of the first group and the objective.

## Notes

- Check: rays from an object 3 m away leave parallel at all three positions, between -0.2 and 0.0
  dioptres. The angular magnification from the rays is 0.404, 0.641 and 1.027.
- The printed pupil diameter is taken as the one at the eye, where the stop is. The table marks no
  stop.
- The table prints the glass 1.5254 also behind surface 9, the exit face of the first prism. With
  glass there the light would leave the finder with -1.3 to -1.6 dioptres. With air it leaves
  parallel at all three positions, as in the other examples of the patent, so air is used.
- Surface 8 is a roof: two mirrors at 90 degrees. The table gives only its edge, so it stands here
  as one flat mirror, which leaves left and right exchanged.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
