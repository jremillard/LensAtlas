# Zoom viewfinder with two free-form prisms, magnification 0.41 to 0.94, example 6

- lens: US6178052B1/example-6
- source: US6178052B1
- example: Numerical Example 6, in text.md
- type: viewfinder, zoom, freeform prisms
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

A whole zoom viewfinder by Olympus. A negative and a positive lens in front change their distances
to set the magnification. Behind them two prisms fold the light with three inner mirrors and work
as the rest of the objective and as the eyepiece. Four of their faces are free-form.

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
  the angle. Angles count counterclockwise in the plane of the drawing. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients of z = C_5 y² + C_6 x y + C_7 x² + C_8 y³
  + C_9 x y² + C_10 x² y + C_11 x³ and so on.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d4 | d6 | half field (deg) | half field x and y (deg) | entrance pupil diameter |
|---|---|---|---|---|---|
| 1 | 8.12729 | 0.87509 | 14.50 | 12.02 x 8.35 | 2 |
| 2 | 4.45007 | 3.49859 | 9.53 | 7.9 x 5.4 | 2.96 |
| 3 | 1.85003 | 8.07038 | 6.05 | 5.035 x 3.375 | 4.5 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.2 | 1.4924 / 57.7 | plane cover, surface 1 in the patent |
| 2 | sphere | infinity | 1.35 | air | surface 2 in the patent |
| 3 | sphere | -12.11 | 1 | 1.5842 / 30.5 | surface 3 in the patent |
| 4 | sphere | 10.632 | d4 | air | surface 4 in the patent |
| 5 | even asphere | 7.573 | 2.8 | 1.5256 / 56.4 | surface 5 in the patent |
| 6 | even asphere | -7.753 | d6 | air | surface 6 in the patent |
| 7 | XY polynomial | infinity | 5 | 1.5256 / 56.4 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -5.663119 | mirror | mirror inside the prism, surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -10 | 1.4526 / 56.4 | surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.5677273 | mirror | mirror inside the prism, surface 10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -6.9282032 | mirror | mirror inside the prism, surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -1.54 | air | surface 12 in the patent |
| 18 | sphere | infinity | -1.5 | 1.4924 / 57.7 | plane cover, surface 13 in the patent |
| 19 | sphere | infinity | -13.96 | air | surface 14 in the patent |
| 20 | sphere | infinity |  | air | stop, surface 15 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.0867 | -6.402000E-04 | 7.398100E-07 | -2.494800E-06 | 1.087100E-07 |
| 6 | 0 | 4.855400E-04 | -3.465800E-05 | 1.647900E-06 | -2.866200E-08 |

| term | surface 7 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.031737 | 0.0074402 | -0.005331 | 0.046336 |
| x^0 y^2 | 0.035269 | 0.007084 | -0.0045395 | 0.039732 |
| x^2 y^1 | 6.558100E-05 | -2.028200E-04 | -1.093500E-04 |  |
| x^2 y^3 | 4.723800E-05 | -6.107700E-05 | -1.696400E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | -36 | 0 | 0 | decenter first |
| 10 | 0 | -4.1144968 | -36 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -24 | 0 | 0 | decenter first |
| 14 | 0 | 2.0336832 | -54 | 0 | 0 | decenter first |
| 16 | 0 | -4 | -30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| axis_angle | angle under which the ray straight through the middle leaves | position 1, field (0, 0) | 0 | deg | 0.02 | printed | the table counts along the middle ray, and the patent is a viewfinder |

## Printed but not compared

- Magnification and power at the eye: not printed.

## Notes

- Check: with the object at infinity the light leaves parallel within 0.03 degrees at all three
  positions and for all fields. From the rays the angular magnification is 0.407, 0.605 and 0.944.
- The prism with the surfaces 9 to 12 has the index 1.4526. The other prism has 1.5256 with the
  same Abbe number, which looks like two digits exchanged. The rays settle it: with 1.4526 the
  light leaves parallel, with 1.5256 it is blurred by 0.15 degrees. So 1.4526 is used.
- The patent gives the half fields and the entrance pupil only for the two ends. The values for
  the middle position were calculated for the same field at the eye and the same exit pupil (4.8
  mm).
- The stop is taken at the pupil plane of the table, where the eye is.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
